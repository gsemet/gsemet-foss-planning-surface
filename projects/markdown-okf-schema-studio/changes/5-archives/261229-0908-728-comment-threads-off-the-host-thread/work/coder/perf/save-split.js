"use strict";
/**
 * CR-663 debugger: one comment on the campaign's 2 MB document, split into its parts.
 *
 * The real page (preview runtime, unminified) in headless Chromium and the real PreviewManager over the
 * in-memory document store (test/session/threadChangeFixture) in this Node process. The page's
 * previewCommentCreate is handed to the host; the host's previewThreadChange is handed back to the page.
 * Each side is CPU-profiled and the host's cross-module calls are timed. No VS Code: no IPC, no real
 * WorkspaceEdit. It changes nothing in the worktree (compiled out/ is only read).
 *
 * usage: node --import ./scripts/register-myst-patches.mjs save-split.js <worktree> (run from the worktree)
 *   [--saves 5] [--start 11] [--markdown-threads] [--count] [--patch lazy,merge] [--verify]
 *   --start: the probe paragraph of the first comment (the campaign's is 11, then 9 further each time).
 *   --count: counts compareDocumentPosition calls (it adds overhead). --patch: see trial-patches.js.
 */
const path = require("node:path");
const fs = require("node:fs");
const os = require("node:os");
const { pathToFileURL } = require("node:url");
const { createRequire } = require("node:module");
const inspector = require("node:inspector/promises");

const W = path.resolve(process.argv[2]);
const R2 = process.argv.includes("--markdown-threads");
const option = (name, fallback) => process.argv.includes(name) ? process.argv[process.argv.indexOf(name) + 1] : fallback;
const SAVES = Number(option("--saves", "5"));
const START = Number(option("--start", "11"));
const PATCHES = option("--patch", "").split(",").filter(Boolean);
const trial = require("./trial-patches.js");
const req = createRequire(path.join(W, "package.json"));
// CR-728 copy: --out <compiled dir> runs another build of the sources; --worker sets the render worker on the host.
const OUT = path.resolve(option("--out", path.join(W, "out")));
const WORKER = process.argv.includes("--worker");
const out = (file) => require(path.join(OUT, file));
const { chromium } = req("playwright-core");

const { perfComplexDocument } = out("test/probe/perfComplexDocument.js");
const { arm, awaitProbe, readPageState } = out("test/probe/perfComplexMeasure.js");
// The page side is not changed by CR-728: its harness always comes from the worktree (it builds from the repository root).
const { buildPage, openPage } = require(path.join(W, "out", "test/page/chromiumPage.js"));
const { fixture, root: hostRoot, settle } = out("test/session/threadChangeFixture.js");
const format = out("src/core/comments/inFileFormat.js");
const source = out("src/core/comments/inFileSource.js");

const BUTTON = "[data-okf-comment-create]";
const BOX = "[data-okf-comment-compose]";
const SAVE = "[data-okf-comment-compose-save]";
const INPUT = "[data-okf-comment-compose-input]";

const log = (...parts) => console.log(...parts);
const ms = (value) => Math.round(value);
const pause = (time) => new Promise((resolve) => setTimeout(resolve, time));
const load = () => os.cpus().reduce((all, cpu) => {
  const total = Object.values(cpu.times).reduce((a, b) => a + b, 0);
  return { idle: all.idle + cpu.times.idle, total: all.total + total };
}, { idle: 0, total: 0 });
async function machineLoad() {
  const a = load();
  await pause(2000);
  const b = load();
  return Math.round(100 * (1 - (b.idle - a.idle) / (b.total - a.total)));
}

/** Busy, GC, top self time and top inclusive time (each function once per stack) of a CPU profile. */
function analyse(profile, watch, top = 14) {
  const byId = new Map(profile.nodes.map((node) => [node.id, node]));
  const parent = new Map();
  for (const node of profile.nodes) for (const child of node.children ?? []) parent.set(child, node.id);
  const keyOf = (node) => {
    const { functionName, url, lineNumber } = node.callFrame;
    const file = url ? url.split("/").pop().split("\\").pop().split("?")[0] : "native";
    return `${functionName || "(anonymous)"} ${file}${url ? `:${lineNumber + 1}` : ""}`;
  };
  const stacks = new Map();
  const stackOf = (id) => {
    let keys = stacks.get(id);
    if (!keys) {
      const names = new Set();
      const keySet = new Set();
      for (let at = id; at !== undefined; at = parent.get(at)) {
        const node = byId.get(at);
        names.add(node.callFrame.functionName);
        keySet.add(keyOf(node));
      }
      keys = { names, keySet };
      stacks.set(id, keys);
    }
    return keys;
  };
  let busy = 0;
  let gc = 0;
  const self = new Map();
  const inclusive = new Map();
  const watched = new Map(watch.map((name) => [name, 0]));
  profile.samples.forEach((id, index) => {
    const node = byId.get(id);
    const name = node.callFrame.functionName;
    if (name === "(idle)" || name === "(root)") return;
    const time = Math.max(0, profile.timeDeltas[index] ?? 0) / 1000;
    busy += time;
    if (name === "(garbage collector)") gc += time;
    self.set(keyOf(node), (self.get(keyOf(node)) ?? 0) + time);
    const { names, keySet } = stackOf(id);
    for (const key of keySet) inclusive.set(key, (inclusive.get(key) ?? 0) + time);
    for (const wanted of watch) if (names.has(wanted)) watched.set(wanted, watched.get(wanted) + time);
  });
  const best = (map) => [...map].sort((a, b) => b[1] - a[1]).slice(0, top)
    .map(([key, time]) => `      ${String(ms(time)).padStart(6)} ms  ${key}`).join("\n");
  const callers = new Map();
  profile.samples.forEach((id, index) => {
    const node = byId.get(id);
    if (!/^(compareDocumentPosition|querySelectorAll|writeUtf8String|getBoundingClientRect)$/.test(node.callFrame.functionName)) return;
    const chain = [node.callFrame.functionName];
    for (let at = parent.get(id); at !== undefined && chain.length < 5; at = parent.get(at)) chain.push(keyOf(byId.get(at)));
    const key = chain.join(" < ");
    callers.set(key, (callers.get(key) ?? 0) + Math.max(0, profile.timeDeltas[index] ?? 0) / 1000);
  });
  return { busy, gc, watched, self: best(self), inclusive: best(inclusive), callers: best(callers) };
}

function report(title, profile, watch, detail) {
  const result = analyse(profile, watch);
  log(`  [${title}] busy ${ms(result.busy)} ms, gc ${ms(result.gc)} ms`);
  log(`    inclusive by name: ${[...result.watched].filter(([, v]) => v > 0.5).map(([k, v]) => `${k}=${ms(v)}`).join(" ")}`);
  if (detail) log(`    top self:\n${result.self}\n    top inclusive:\n${result.inclusive}\n    callers:\n${result.callers}`);
}

const PAGE_WATCH = [
  "selectionOf", "selectionBetween", "RawCopyTree", "number", "edge", "readSelection", "open", "applyThreadChange", "plan",
  "renumber", "followThreadChange", "remapLines", "measure", "setThreads", "place", "planThreads", "highlight",
  "textContentOf", "threadsPosted", "update", "unwrap", "refresh", "build", "elementAt", "sanitize", "contentOf", "walkRuns",
];
const HOST_WATCH = [
  "handlePageMessage", "handleCreate", "planNewThread", "topLevelBlocks", "readThreadSource", "parseThreadSource", "mystParse",
  "plainPage", "renderMyst", "renderedPage", "renderPage", "comparable", "sameOtherThreads", "scanSource", "findThreadComments", "resolveStart",
  "textBetween", "editDocument", "classifyCreate", "parseSidecar", "fileThreads", "reanchorThreads", "postedDocumentThreads",
  "noteTold", "threadsFor", "collect", "structuredClone", "hashText", "recordAfterThreadChange", "applyWrittenEdits",
];

/** Times every call of the named exports of the compiled sources (cross-module calls go through them). */
const calls = [];
function timeExports(names) {
  for (const module of Object.values(require.cache)) {
    if (!module.filename.startsWith(path.join(OUT, "src"))) continue;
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

/** Markers in the Markdown for every thread of the comments file, its blocks at the end (R2). */
function threadsInMarkdown(text, sidecar) {
  const lines = text.split("\n");
  const blocks = [];
  let placed = 0;
  for (const thread of JSON.parse(sidecar).threads) {
    const index = thread.anchor.line - 1;
    let line = lines[index];
    if (line === undefined) continue;
    const at = line.indexOf(thread.anchor.quote);
    if (at < 0) continue;
    lines[index] = line.slice(0, at) + format.markerText(thread.id, "start") + thread.anchor.quote
      + format.markerText(thread.id, "end") + line.slice(at + thread.anchor.quote.length);
    blocks.push(format.serializeThreadBlock(thread.id, thread.resolved, thread.comments, "\n"));
    placed += 1;
  }
  return { text: `${lines.join("\n").replace(/\n*$/u, "")}\n\n${blocks.join("\n\n")}\n`, placed };
}

/** The same drag target as the campaign's `probeTarget` with words. Runs in the page. */
function probeTarget(index) {
  const paragraphs = [...document.querySelectorAll("#sphinx-myst-preview-content p")]
    .filter((item) => (item.textContent ?? "").startsWith("Probe ") && !item.closest("li, table"));
  const paragraph = paragraphs[index % paragraphs.length];
  paragraph.scrollIntoView({ block: "center", behavior: "instant" });
  const texts = [...paragraph.childNodes].filter((node) => node.nodeType === 3 && node.nodeValue.trim() !== "");
  const last = texts[texts.length - 1];
  const rect = (offset) => {
    const range = document.createRange();
    range.setStart(last, offset);
    range.setEnd(last, offset + 1);
    return range.getClientRects()[0];
  };
  const from = rect(12);
  const to = rect(30);
  return { from: { x: from.left + 1, y: from.top + from.height / 2 }, to: { x: to.right - 1, y: to.top + to.height / 2 }, paragraphs: paragraphs.length };
}

async function main() {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), "cr663-split-"));
  const browser = await chromium.launch();
  try {
    const generated = perfComplexDocument("2m", "mix");
    let text = generated.files["report.md"];
    let sidecar = generated.files["report.comments.json"];
    const writeBeside = (folder) => {
      for (const [name, content] of Object.entries(generated.files)) {
        if (name === "report.md" || name === "report.comments.json") continue;
        const target = path.join(folder, name);
        fs.mkdirSync(path.dirname(target), { recursive: true });
        fs.writeFileSync(target, content);
      }
    };
    writeBeside(temp);
    writeBeside(hostRoot);
    if (R2) {
      const converted = threadsInMarkdown(text, sidecar);
      text = converted.text;
      sidecar = undefined;
      const parsed = await source.readThreadSource(text);
      log(`R2: ${converted.placed} threads written in the Markdown, ${parsed.threads.length} read back`);
    } else {
      sidecar = sidecar.replace('"report.md"', '"a.md"');
    }
    log(`document: ${text.length} chars, ${text.split("\n").length} lines; load ${await machineLoad()} %`);

    const buildStart = performance.now();
    const pagePath = await buildPage(text, undefined, path.join(temp, "doc.md"), {}, 1);
    log(`page built in ${ms(performance.now() - buildStart)} ms`);
    const bundle = path.join(temp, "out", "bundle", "preview.js");
    for (const name of PATCHES) {
      fs.writeFileSync(bundle, trial[name](fs.readFileSync(bundle, "utf8"), process.argv.includes("--verify")));
    }
    log(`trial patches: ${PATCHES.join(",") || "none (the bundle of HEAD, not minified)"}; first probe ${START}`);
    const page = await openPage(browser, pagePath);
    await page.setViewportSize({ width: 1000, height: 800 });
    await pause(8000);
    const state = await page.evaluate(readPageState);
    log(`page: ${state.elements} elements, ${state.marks} marks`);

    const host = fixture({ text, ...(sidecar ? { sidecar } : {}) });
    const renderer = WORKER ? out("src/node-services/renderWorker.js").createWorkerRenderer() : undefined;
    if (renderer) { host.manager.host.previewRenderer = renderer; renderer.warm(); }
    log(`compiled: ${path.basename(OUT)}; render worker set on the host: ${WORKER}`);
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
    timeExports(["planNewThread", "topLevelBlocks", "readThreadSource", "editDocument", "classifyCreate", "parseSidecar",
      "postedDocumentThreads", "reanchorThreads", "renderMyst", "onlyPassage", "placementContextOf"]);
    const timeMethod = (object, name) => {
      const original = object[name].bind(object);
      object[name] = async (...args) => {
        const start = performance.now();
        try { return await original(...args); } finally { calls.push({ name, ms: performance.now() - start }); }
      };
    };
    timeMethod(host.manager.comments, "threadsFor");

    const identity = await page.evaluate(() => {
      const ready = window.__posted.find((entry) => entry.type === "previewReady");
      return { documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId };
    });
    let pageRevision = identity.revision;
    const toPage = (message) => page.evaluate((payload) => {
      window.dispatchEvent(new MessageEvent("message", { data: payload }));
    }, message);
    const address = (message) => ({ ...message, documentId: identity.documentId, requestId: identity.requestId, revision: pageRevision });

    host.manager.comments.schedule(host.preview, 0);
    for (let tries = 0; tries < 600 && !host.posted.some((m) => m.type === "previewComments"); tries += 1) await pause(100);
    const comments = host.posted.find((m) => m.type === "previewComments");
    log(`threads posted to the page: ${comments.threads.length}`);
    await toPage(address(comments));
    await pause(5000);
    log(`page with threads: ${(await page.evaluate(readPageState)).marks} marks`);

    const cdp = await page.context().newCDPSession(page);
    await cdp.send("Profiler.enable");
    await cdp.send("Profiler.setSamplingInterval", { interval: 500 });
    await cdp.send("Performance.enable");
    const metrics = async () => Object.fromEntries((await cdp.send("Performance.getMetrics")).metrics.map((m) => [m.name, m.value]));
    const spent = (before, after) => ["ScriptDuration", "RecalcStyleDuration", "LayoutDuration", "TaskDuration"]
      .map((name) => `${name.replace("Duration", "")} ${ms((after[name] - before[name]) * 1000)}`).join(", ");
    const node = new inspector.Session();
    node.connect();
    await node.post("Profiler.enable");
    await node.post("Profiler.setSamplingInterval", { interval: 500 });

    if (process.argv.includes("--count")) {
      await page.evaluate(() => {
        window.__compare = 0;
        const original = Node.prototype.compareDocumentPosition;
        Node.prototype.compareDocumentPosition = function counted(other) { window.__compare += 1; return original.call(this, other); };
      });
    }
    for (let save = 0; save < SAVES; save += 1) {
      log(`\n=== comment ${save}${save === 0 ? " (first of the session)" : ""}`);
      const index = START + save * 9;
      await page.evaluate(() => window.getSelection().removeAllRanges());
      await page.evaluate(probeTarget, index);
      await pause(600);
      const target = await page.evaluate(probeTarget, index);
      await pause(300);
      await page.mouse.move(target.from.x, target.from.y);
      await page.mouse.down();
      await page.mouse.move(target.to.x, target.to.y, { steps: 20 });
      await page.mouse.up();
      await page.waitForSelector(BUTTON, { timeout: 10000 }).catch(async (error) => {
        log("no Comment button", JSON.stringify(await page.evaluate(({ target, box }) => ({
          box: document.querySelector(box)?.outerHTML.slice(0, 200), selection: String(window.getSelection()).slice(0, 80),
          hit: document.elementFromPoint(target.from.x, target.from.y)?.outerHTML.slice(0, 200),
          dialogs: [...document.querySelectorAll("[role=dialog]")].map((d) => d.outerHTML.slice(0, 150)),
          target,
        }), { target, box: BOX })));
        throw error;
      });
      await pause(500);

      const detail = save < 2 || save === SAVES - 1;
      await cdp.send("Profiler.start");
      let before = await metrics();
      await arm(page.mainFrame(), { start: "click", until: { kind: "selector", selector: BOX }, timeoutMs: 60000 });
      await page.locator(BUTTON).click();
      const box = (await awaitProbe(page.mainFrame())).ms;
      let after = await metrics();
      let { profile } = await cdp.send("Profiler.stop");
      log(`compose box: ${ms(box)} ms (${spent(before, after)})`);
      report("page, compose box", profile, PAGE_WATCH, detail);
      // CR-728: the page tells the host a box opened; without it the host takes the passage for an older one.
      const opened = await page.evaluate(() => window.__posted.filter((m) => m.type === "previewCommentBoxOpen").at(-1));
      if (opened) {
        await host.manager.handlePageMessage(host.preview, {
          ...opened, documentId: host.preview.stage.activeDocumentIdentity, requestId: 1, revision: host.preview.stage.activeDocumentRevision,
        });
      }
      log(`box open told to the host: ${Boolean(opened)}`);

      await page.locator(INPUT).fill(`Lorem ipsum review comment ${save}.`);
      await pause(300);
      await page.evaluate(() => { window.__posted.length = 0; });
      await cdp.send("Profiler.start");
      const clickStart = await page.evaluate((selector) => {
        const start = performance.now();
        document.querySelector(selector).click();
        return performance.now() - start;
      }, SAVE);
      await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewCommentCreate"), undefined, { timeout: 60000 });
      ({ profile } = await cdp.send("Profiler.stop"));
      const create = await page.evaluate(() => window.__posted.find((m) => m.type === "previewCommentCreate"));
      log(`page, Save click to post: ${ms(clickStart)} ms`);

      calls.length = 0;
      let longest = 0;
      let last = performance.now();
      const gap = () => { const now = performance.now(); longest = Math.max(longest, now - last); last = now; };
      const timer = setInterval(gap, 5);
      const known = host.changes().length;
      await node.post("Profiler.start");
      const hostStart = performance.now();
      let posted;
      const request = host.manager.handlePageMessage(host.preview, {
        ...create, documentId: host.preview.stage.activeDocumentIdentity, requestId: 1, revision: host.preview.stage.activeDocumentRevision,
      });
      for (;;) {
        if (host.changes().length > known) { posted = performance.now() - hostStart; break; }
        if (performance.now() - hostStart > 90000) break;
        await new Promise((resolve) => setImmediate(resolve));
      }
      const hostProfile = (await node.post("Profiler.stop")).profile;
      await request;
      if (posted === undefined) {
        log("no previewThreadChange", JSON.stringify(host.results().at(-1)), "renders:", host.renders.length);
        break;
      }
      gap();
      clearInterval(timer);
      log(`host, create message to previewThreadChange: ${ms(posted)} ms, longest host block ${ms(longest)} ms`);
      const total = new Map();
      for (const call of calls) {
        const entry = total.get(call.name) ?? { ms: 0, n: 0 };
        total.set(call.name, { ms: entry.ms + call.ms, n: entry.n + 1 });
      }
      log(`    timed calls: ${[...total].map(([name, v]) => `${name}=${ms(v.ms)}ms/${v.n}`).join(" ")}`);
      report("host", hostProfile, HOST_WATCH, detail);

      const change = host.changes().at(-1);
      const message = { ...address(change), newRevision: pageRevision + 1 };
      log(`    message: ${JSON.stringify(change).length} chars, threads ${JSON.stringify(change.threads).length} chars, ${change.threads.length} threads`);
      const result = host.results().at(-1);
      const marksBefore = (await page.evaluate(readPageState)).marks;
      await cdp.send("Profiler.start");
      before = await metrics();
      const applied = await page.evaluate(async ([payload, outcome]) => {
        const start = performance.now();
        window.dispatchEvent(new MessageEvent("message", { data: payload }));
        const sync = performance.now() - start;
        window.dispatchEvent(new MessageEvent("message", { data: outcome }));
        const count = () => document.querySelectorAll("mark[data-okf-comment-thread], [data-okf-comment-badge]").length;
        await new Promise((resolve) => requestAnimationFrame(() => setTimeout(resolve, 0)));
        return { sync, frame: performance.now() - start, marks: count() };
      }, [message, { ...address(result), revision: pageRevision + 1 }]);
      after = await metrics();
      ({ profile } = await cdp.send("Profiler.stop"));
      const answered = await page.evaluate(() => window.__posted.filter((m) => /^previewThreadChange/.test(m.type)).map((m) => m.type));
      if (process.argv.includes("--count")) log(`compareDocumentPosition calls so far: ${await page.evaluate(() => window.__compare)}`);
      log(`selection posted: ${JSON.stringify(create.selection)}`);
      if (process.argv.includes("--verify")) log(`merged spans: ${await page.evaluate(() => `${window.__asked} answers, ${window.__differ || 0} differ from the old expression`)}`);
      log(`box closed: ${await page.evaluate((box) => !document.querySelector(box), BOX)}, result ${JSON.stringify(result).slice(0, 120)}`);
      log(`page, apply: handler ${ms(applied.sync)} ms, to frame ${ms(applied.frame)} ms (${spent(before, after)}); marks ${marksBefore} -> ${applied.marks}; ${answered}`);
      report("page, apply", profile, PAGE_WATCH, detail);
      if (!answered.includes("previewThreadChangeApplied")) break;
      pageRevision += 1;
      await host.answer("previewThreadChangeApplied", change.newRevision);
      await settle();
      await pause(2000);
      log(`replica total of this Save (click+host+apply, no IPC, no real write): ${ms(clickStart + posted + applied.frame)} ms`);
    }
    node.disconnect();
    if (renderer) { log(`renderer: ${JSON.stringify(renderer.stats())}`); renderer.dispose(); }
    log(`\nload after ${await machineLoad()} %`);
  } finally {
    await browser.close();
    fs.rmSync(temp, { recursive: true, force: true, maxRetries: 5 });
  }
}

main().then(() => process.exit(0), (error) => { console.error(error); process.exit(1); });
