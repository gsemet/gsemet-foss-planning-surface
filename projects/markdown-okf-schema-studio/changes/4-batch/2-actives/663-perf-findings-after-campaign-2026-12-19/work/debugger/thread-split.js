"use strict";
/**
 * CR-663 debugger, part 4: the campaign's thread journey on the 2 MB document, replayed in the replica of
 * save-split.js (real unminified page in headless Chromium, real PreviewManager over the in-memory store).
 * For each action: the host's calls, which messages it posts, whether the page takes or refuses the update
 * (and at which check), whether a render is asked, and the page time of each message. A render the host
 * asks for is emulated by building the page again from the new text. No IPC, no real write. Reads only out/.
 *
 * usage (from the worktree): node --import ./scripts/register-myst-patches.mjs thread-split.js <worktree> [--rounds 3] [--size 2m] [--detail]
 */
const path = require("node:path");
const fs = require("node:fs");
const os = require("node:os");
const { createRequire } = require("node:module");
const inspector = require("node:inspector/promises");

const W = path.resolve(process.argv[2]);
const option = (name, fallback) => process.argv.includes(name) ? process.argv[process.argv.indexOf(name) + 1] : fallback;
const ROUNDS = Number(option("--rounds", "3"));
const SIZE = option("--size", "2m");
const DETAIL = process.argv.includes("--detail");
// --trial: in the temporary copy of the page bundle only, withdraw the highlights of every added thread (not only of a moved edge).
const TRIAL = process.argv.includes("--trial");

/** Logs which `return undefined` / `return false` of the thread-only rule of the host was taken. */
const Module = require("node:module");
const compileJs = Module._extensions[".js"];
Module._extensions[".js"] = function (module, filename) {
  if (!filename.endsWith(path.join("core", "comments", "threadOnlyChange.js"))) return compileJs(module, filename);
  const source = fs.readFileSync(filename, "utf8").split("\n").map((line, index) => {
    if (!/function (deletionOnly|neighboursStaySeparate)|return (undefined|false|void 0);/.test(line)) return line;
    const label = JSON.stringify(`threadOnlyChange.js:${index + 1} ${line.trim().slice(0, 140)}`);
    return line.replace(/return (undefined|false|void 0);/, (whole, value) => `return (global.__hostWhy = global.__hostWhy || []).push(${label}), ${value};`);
  }).join("\n");
  module._compile(source, filename);
};
const req = createRequire(path.join(W, "package.json"));
const out = (file) => require(path.join(W, "out", file));
const { chromium } = req("playwright-core");

const { perfComplexDocument } = out("test/probe/perfComplexDocument.js");
const { buildPage, openPage } = out("test/page/chromiumPage.js");
const { fixture, root: hostRoot, settle } = out("test/session/threadChangeFixture.js");

const POPOVER = "[data-okf-comment-popover]";
const log = (...parts) => console.log(...parts);
const ms = (value) => Math.round(value);
const pause = (time) => new Promise((resolve) => setTimeout(resolve, time));

/** Records, in window.__why, which check of `plan` / `spotOf` of the thread change failed. */
function explainRefusal(bundle) {
  const from = bundle.indexOf("// src/page/features/threadChange.ts");
  const to = bundle.indexOf("\n  // src/", from + 10);
  if (from < 0 || to < 0) throw new Error("threadChange.ts not found in the bundle");
  let count = 0;
  const part = bundle.slice(from, to).split("\n").map((line) => {
    if (!/return (void 0|undefined);/.test(line)) return line;
    count += 1;
    const label = JSON.stringify(line.trim().slice(0, 150));
    return line.replace(/return (void 0|undefined);/, `return (window.__why = window.__why || []).push(${label}), void 0;`);
  }).join("\n");
  log(`refusal points instrumented: ${count}`);
  let patched = part;
  if (TRIAL) {
    patched = part.replace("update.remove.length > 0 && update.add.length > 0 ?", "update.add.length > 0 ?");
    if (patched === part) throw new Error("trial line not found in the bundle");
    log("TRIAL: highlights of added threads are withdrawn before the plan");
  }
  return bundle.slice(0, from) + patched + bundle.slice(to);
}

function watched(profile, names) {
  const byId = new Map(profile.nodes.map((node) => [node.id, node]));
  const parent = new Map();
  for (const node of profile.nodes) for (const child of node.children ?? []) parent.set(child, node.id);
  const cache = new Map();
  const stackOf = (id) => {
    let set = cache.get(id);
    if (!set) {
      set = new Set();
      for (let at = id; at !== undefined; at = parent.get(at)) set.add(byId.get(at).callFrame.functionName);
      cache.set(id, set);
    }
    return set;
  };
  let busy = 0;
  let gc = 0;
  const total = new Map(names.map((name) => [name, 0]));
  const self = new Map();
  profile.samples.forEach((id, index) => {
    const node = byId.get(id);
    const name = node.callFrame.functionName;
    if (name === "(idle)" || name === "(root)" || name === "(program)") return;
    const time = Math.max(0, profile.timeDeltas[index] ?? 0) / 1000;
    busy += time;
    if (name === "(garbage collector)") gc += time;
    self.set(name || "(anonymous)", (self.get(name || "(anonymous)") ?? 0) + time);
    for (const wanted of names) if (stackOf(id).has(wanted)) total.set(wanted, total.get(wanted) + time);
  });
  const show = (map, least) => [...map].filter(([, v]) => v >= least).sort((a, b) => b[1] - a[1])
    .map(([k, v]) => `${k}=${ms(v)}`);
  return `busy ${ms(busy)} gc ${ms(gc)} | ${show(total, 8).join(" ")}${DETAIL ? ` | self: ${show(self, 20).slice(0, 14).join(" ")}` : ""}`;
}

const PAGE_WATCH = ["applyThreadChange", "plan", "renumber", "followThreadChange", "withdraw", "restore", "setThreads",
  "planThreads", "begin", "end", "touches", "overlapping", "measure", "remapLines", "build", "refresh", "update", "normalize"];
const HOST_WATCH = ["mystParse", "renderMyst", "readThreadSource", "parseThreadSource", "findThreadComments", "scanSource",
  "textBetween", "resolveStart", "topLevelBlocks", "plainPage", "comparable", "reanchorThreads", "parseSidecar",
  "serializeSidecar", "structuredClone", "classifyCreate", "classifyThreadChange", "planJsonMove", "postedDocumentThreads",
  "threadsFor", "hashText", "digest", "recordAfterThreadChange", "applyWrittenEdits"];

const calls = [];
function timeExports(names) {
  for (const module of Object.values(require.cache)) {
    if (!module.filename.startsWith(path.join(W, "out", "src"))) continue;
    for (const name of names) {
      const own = Object.getOwnPropertyDescriptor(module.exports, name);
      if (!own || !own.writable || typeof own.value !== "function") continue;
      const original = own.value;
      module.exports[name] = function timed(...args) {
        const start = performance.now();
        const done = () => calls.push({ name, ms: performance.now() - start });
        const value = original.apply(this, args);
        if (value && typeof value.then === "function") return value.finally(done);
        done();
        return value;
      };
    }
  }
}

async function main() {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), "cr663-thread-"));
  const browser = await chromium.launch();
  try {
    const generated = perfComplexDocument(SIZE, "mix");
    const text = generated.files["report.md"];
    const sidecar = generated.files["report.comments.json"].replace('"report.md"', '"a.md"');
    for (const folder of [temp, hostRoot]) {
      for (const [name, content] of Object.entries(generated.files)) {
        if (name === "report.md" || name === "report.comments.json") continue;
        const target = path.join(folder, name);
        fs.mkdirSync(path.dirname(target), { recursive: true });
        fs.writeFileSync(target, content);
      }
    }
    log(`document ${SIZE}: ${text.length} chars`);

    const host = fixture({ text, sidecar });
    const files = host.manager.host.files;
    const stubStat = files.stat;
    const stubRead = files.readFile;
    files.stat = async (file) => {
      try { return await stubStat(file); } catch (error) {
        if (file.endsWith(".comments.json") || !fs.existsSync(file)) throw error;
        const stat = fs.statSync(file);
        return { kind: stat.isDirectory() ? "directory" : "file", size: stat.size, mtimeMs: stat.mtimeMs };
      }
    };
    files.readFile = async (file) => {
      try { return await stubRead(file); } catch (error) {
        if (file.endsWith(".comments.json") || !fs.existsSync(file)) throw error;
        return fs.readFileSync(file);
      }
    };
    timeExports(["readThreadSource", "planJsonMove", "planReply", "planResolve", "planDelete", "classifyThreadChange",
      "classifyCreate", "classifyMove", "parseSidecar", "postedDocumentThreads", "reanchorThreads", "renderMyst",
      "placementContextOf", "editDocument", "recordAfterThreadChange"]);
    const comments = host.manager.comments;
    for (const method of ["threadsFor", "post"]) {
      const original = comments[method].bind(comments);
      comments[method] = async (...args) => {
        const start = performance.now();
        try { return await original(...args); } finally { calls.push({ name: method, ms: performance.now() - start }); }
      };
    }

    let page;
    let cdp;
    let identity;
    let offset;
    let delivered = 0;
    let loads = 0;
    const address = (message) => ({
      ...message, documentId: identity.documentId, requestId: identity.requestId,
      revision: message.revision + offset, ...(message.newRevision !== undefined ? { newRevision: message.newRevision + offset } : {}),
    });
    const toHost = (message) => host.manager.handlePageMessage(host.preview, {
      ...message, documentId: host.preview.stage.activeDocumentIdentity, requestId: 1,
      revision: message.revision - offset, ...(message.newRevision !== undefined ? { newRevision: message.newRevision - offset } : {}),
    });
    const send = (payload) => page.evaluate(async (message) => {
      const start = performance.now();
      window.dispatchEvent(new MessageEvent("message", { data: message }));
      const sync = performance.now() - start;
      await new Promise((resolve) => requestAnimationFrame(() => setTimeout(resolve, 0)));
      return { sync, frame: performance.now() - start };
    }, payload);

    /** A page of the current text (the first one, or the one a render gives). */
    async function load() {
      const current = host.document.getText();
      loads += 1;
      const folder = path.join(temp, `load${loads}`);
      fs.mkdirSync(folder, { recursive: true });
      for (const [name, content] of Object.entries(generated.files)) {
        if (name === "report.md" || name === "report.comments.json") continue;
        const target = path.join(folder, name);
        fs.mkdirSync(path.dirname(target), { recursive: true });
        fs.writeFileSync(target, content);
      }
      const pagePath = await buildPage(current, undefined, path.join(folder, "doc.md"), {}, 1);
      const bundle = path.join(folder, "out", "bundle", "preview.js");
      fs.writeFileSync(bundle, explainRefusal(fs.readFileSync(bundle, "utf8")));
      if (page) await page.close();
      page = await openPage(browser, pagePath);
      await page.setViewportSize({ width: 1000, height: 800 });
      await pause(6000);
      identity = await page.evaluate(() => {
        const ready = window.__posted.find((entry) => entry.type === "previewReady");
        return { documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId };
      });
      const stage = host.preview.stage;
      stage.sourceText = current;
      stage.activeDocumentRevision = host.document.revision;
      host.preview.document = host.document;
      offset = identity.revision - stage.activeDocumentRevision;
      const before = host.posted.length;
      // A new page has been told nothing: the host must post the list again even when unchanged.
      host.preview.comments.posted = undefined;
      host.manager.comments.schedule(host.preview, 0);
      for (let tries = 0; tries < 600 && !host.posted.slice(before).some((m) => m.type === "previewComments"); tries += 1) await pause(100);
      const listed = host.posted.slice(before).find((m) => m.type === "previewComments");
      await send(address(listed));
      await pause(4000);
      delivered = host.posted.length;
      cdp = await page.context().newCDPSession(page);
      await cdp.send("Profiler.enable");
      await cdp.send("Profiler.setSamplingInterval", { interval: 500 });
      log(`  page load ${loads}: ${listed.threads.length} threads, ${await page.evaluate(() => document.querySelectorAll("mark[data-okf-comment-thread]").length)} marks`);
    }
    await load();

    const node = new inspector.Session();
    node.connect();
    await node.post("Profiler.enable");
    await node.post("Profiler.setSamplingInterval", { interval: 500 });

    const choose = (index) => page.evaluate((at) => {
      const marks = [...document.querySelectorAll("mark[data-okf-comment-thread]:not([data-okf-comment-resolved])")];
      return marks[at % Math.max(1, marks.length)]?.getAttribute("data-okf-comment-thread") ?? null;
    }, index);
    async function open(id) {
      const find = (threadId) => page.evaluate((wanted) => {
        const mark = [...document.querySelectorAll("mark[data-okf-comment-thread]:not([data-okf-comment-resolved])")]
          .find((candidate) => candidate.getAttribute("data-okf-comment-thread") === wanted);
        if (!mark) return null;
        mark.scrollIntoView({ block: "center", behavior: "instant" });
        const rect = mark.getClientRects()[0] ?? mark.getBoundingClientRect();
        return { x: rect.left + Math.min(rect.width / 2, 20), y: rect.top + rect.height / 2 };
      }, threadId);
      await find(id);
      await pause(600);
      const target = await find(id);
      await pause(200);
      await page.mouse.click(target.x, target.y);
      await page.waitForSelector(POPOVER, { timeout: 15000 });
    }

    async function act(name, type, gesture) {
      await page.evaluate(() => { window.__posted.length = 0; window.__why = []; });
      await gesture();
      await page.waitForFunction((wanted) => window.__posted.some((m) => m.type === wanted), type, { timeout: 60000 });
      const message = await page.evaluate((wanted) => window.__posted.find((m) => m.type === wanted), type);
      const fallbacks = host.preview.probe.threadChangeFallbacks;
      const renders = host.renders.length;
      calls.length = 0;
      global.__hostWhy = [];
      await node.post("Profiler.start");
      const start = performance.now();
      await toHost(message);
      await settle();
      const hostMs = performance.now() - start;
      const hostProfile = (await node.post("Profiler.stop")).profile;
      const total = new Map();
      for (const call of calls) {
        const entry = total.get(call.name) ?? { ms: 0, n: 0 };
        total.set(call.name, { ms: entry.ms + call.ms, n: entry.n + 1 });
      }
      log(`\n[${name}] host ${ms(hostMs)} ms; calls: ${[...total].map(([n, v]) => `${n}=${ms(v.ms)}/${v.n}`).join(" ")}`);
      log(`  host profile: ${watched(hostProfile, HOST_WATCH)}`);
      if (name === "delete" && global.__hostWhy.length) log(`  host rule said no at: ${[...new Set(global.__hostWhy)].join(" | ")}`);
      const posted = host.posted.slice(delivered);
      delivered = host.posted.length;
      log(`  host posted: ${posted.map((m) => `${m.type}${m.type === "previewThreadChange" ? `(remove ${m.update.remove.length}, add ${m.update.add.length}, lines ${JSON.stringify(m.update.lineMap).slice(0, 120)})` : ""}`).join(", ") || "nothing"}; renders asked ${host.renders.length - renders}`);
      let refused = false;
      for (const reply of posted) {
        if (!["previewThreadChange", "previewComments", "previewCommentResult"].includes(reply.type)) continue;
        await page.evaluate(() => { window.__posted.length = 0; });
        await cdp.send("Profiler.start");
        const took = await send(address(reply));
        const { profile } = await cdp.send("Profiler.stop");
        const answers = await page.evaluate(() => window.__posted.filter((m) => /^previewThreadChange/.test(m.type)));
        if (reply.type === "previewThreadChange" && answers.some((m) => m.type === "previewThreadChangeRefused")) {
          log(`  additions refused: ${JSON.stringify(await page.evaluate((update) => {
            const main = document.getElementById("sphinx-myst-preview-content");
            const moved = (line) => update.lineMap.reduce((value, rule) => line >= rule.from ? line + rule.delta : value, line);
            return update.add.map((addition) => {
              const holder = [...main.querySelectorAll("[data-line]")]
                .filter((element) => moved(Number(element.getAttribute("data-line"))) === addition.line)[addition.ordinal];
              const all = holder?.textContent ?? "";
              const walker = holder && document.createTreeWalker(holder, 4);
              let passed = 0;
              let under;
              for (let node = walker?.nextNode(); node && under === undefined; node = walker.nextNode()) {
                if (addition.offset >= passed && addition.offset <= passed + node.data.length && node.data.length > 0) under = node.parentNode.outerHTML.slice(0, 120);
                passed += node.data.length;
              }
              return { textNodeParent: under, place: addition.place, side: addition.side, line: addition.line, ordinal: addition.ordinal, tag: addition.tag, parent: addition.parent,
                offset: addition.offset, near: addition.near, holder: holder?.localName, atOffset: all.slice(Math.max(0, addition.offset - 16), addition.offset + 16),
                length: all.length, start: all.slice(0, 60), html: holder?.outerHTML.slice(0, 500) };
            });
          }, reply.update))}`);
        }
        log(`  page ${reply.type}: handler ${ms(took.sync)} ms, to frame ${ms(took.frame)} ms; ${watched(profile, PAGE_WATCH)}`);
        for (const answer of answers) {
          log(`  page answered ${answer.type}${answer.type === "previewThreadChangeRefused" ? ` why: ${JSON.stringify(await page.evaluate(() => window.__why))}` : ""}`);
          refused ||= answer.type === "previewThreadChangeRefused";
          await toHost(answer);
          await settle();
        }
      }
      const fell = host.preview.probe.threadChangeFallbacks - fallbacks;
      const asked = host.renders.length - renders;
      log(`  => ${fell ? "FALLBACK" : asked ? "render (not counted as fallback)" : "in place"}; refused ${refused}`);
      if (asked) await load();
      else delivered = host.posted.length;
    }

    for (let index = 0; index < ROUNDS; index += 1) {
      const id = await choose(index);
      log(`\n=== round ${index}: thread ${id}`);
      const reply = async (name) => {
        await page.locator("[data-okf-comment-reply-input]").fill(`Lorem ipsum thread ${name} ${index}.`);
        await act(name, "previewCommentReply", () => page.locator(`${POPOVER} [data-okf-comment-reply-send]`).click());
      };
      const ensure = async () => { if (await page.locator(POPOVER).count() !== 1) await open(id); };
      await open(id);
      await reply("first action (move)");
      await ensure();
      await reply("reply");
      await ensure();
      await act("resolve", "previewCommentResolve", () => page.locator(`${POPOVER} [data-okf-comment-resolve]`).click());
      await ensure();
      await act("reopen", "previewCommentResolve", () => page.locator(`${POPOVER} [data-okf-comment-resolve]`).click());
      await ensure();
      await page.locator(`${POPOVER} [data-okf-comment-delete]`).click();
      await act("delete", "previewCommentDelete", () => page.locator("[data-okf-comment-delete-yes]").click());
    }
    node.disconnect();
    log(`\nfallbacks ${host.preview.probe.threadChangeFallbacks}, renders asked ${host.renders.length}, in place ${host.preview.probe.threadChanges}`);
  } finally {
    await browser.close();
    fs.rmSync(temp, { recursive: true, force: true, maxRetries: 5 });
  }
}

main().then(() => process.exit(0), (error) => { console.error(error); process.exit(1); });
