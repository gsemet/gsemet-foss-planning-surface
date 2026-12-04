// Copied from CR-543 work/debugger/live.cjs for CR-545; adds case c2: one-word edit at BASE2 (this change's base).
// CR-543 live measure (order O-94). Elements restyled and milliseconds of one comment save or one-word edit.
// The real session layer (PreviewManager of the tree under test, in-memory document store, real files)
// drives the real page in Chromium: no message is made up by the probe.
// Run from the CR's worktree, after `npm run compile` there and in the base export:
//   node --import ./scripts/register-myst-patches.mjs <this file> <reps> <out.jsonl> [cases] [modes]
// BASE=<built export of origin/main below the worktree> (default out/base-8a9df92f), PROBE_TMP=<scratch>.
// PROBE_FIRST=<n> numbers the first repetition (a series split over several runs keeps rotating the case order).
// Each row carries cpuBusy, the share of all processors busy during its traced window (this probe included).
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const HEAD = process.cwd();
const BASE = path.resolve(process.env.BASE || "out/base-8a9df92f");
const BASE2 = path.resolve(process.env.BASE2);
const REPS = Number(process.argv[2]);
const OUT = path.resolve(process.argv[3]);
const CASES = (process.argv[4] || "a,b,c,chead,idle").split(",");
const MODES = (process.argv[5] || "off,on").split(",");
const TMP = process.env.PROBE_TMP || os.tmpdir();
// PROBE_GIT=1: the document is tracked by git and clean when opened; PROBE_GIT=dirty: it already holds one
// uncommitted word, in its last paragraph of that kind. The host then posts incoming-change marks.
const GIT = process.env.PROBE_GIT || "";
const QUIET_MS = 1500;
// PROBE_WARM=1: one unmeasured word edit in a far paragraph before the measured action (cases a, c, chead only).
const WARM = process.env.PROBE_WARM === "1";
// PROBE_VARIANT=attribute|both, a cause check only (head page bundle changed in memory, no file written):
// the width verdicts ignore the root's data-okf-incoming-changes (attribute), and also the blocks'
// data-sphinx-preview-changed (both).
const VARIANT = process.env.PROBE_VARIANT || "";
// "auto" (the shipped restyle test and the earlier figures of this CR) or "default" (the product's: margin)
const WIDTH = process.env.PROBE_WIDTH || "auto";
const VIEWPORT = { width: 670, height: 800 };
// a: save at head; b: save at base; c: one-word edit at base; chead: one-word edit at head; idle: nothing
const TREE = { a: HEAD, a2: BASE2, b: BASE, c: BASE, c2: BASE2, chead: HEAD, idle: HEAD };

const req = createRequire(HEAD + "/package.json");
const { chromium } = req("playwright-core");
const esbuild = req("esbuild");

const noEvent = () => ({ dispose() {} });
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

const trees = new Map();
async function tree(root) {
  if (trees.has(root)) return trees.get(root);
  const out = (p) => require(path.join(root, "out", p));
  const { pageBundleOptions } = await import(pathToFileURL(path.join(root, "scripts", "page-bundle.mjs")).href);
  const { highlightLanguageNames } = out("src/core/render/highlight");
  const edits = [['"data-sphinx-preview-motion", "data-sphinx-preview-sticky-headings-active",',
    '"data-sphinx-preview-motion", "data-sphinx-preview-sticky-headings-active", "data-okf-incoming-changes",']];
  if (VARIANT === "both") edits.push(["[...SOURCE_POSITION_ATTRIBUTES, BADGED]",
    '[...SOURCE_POSITION_ATTRIBUTES, BADGED, "data-sphinx-preview-changed"]']);
  const plugins = !VARIANT || root !== HEAD ? [] : [{ name: "variant", setup(build) {
    build.onLoad({ filter: /widthVerdicts[.]ts$/ }, (args) => {
      let contents = fs.readFileSync(args.path, "utf8");
      for (const [from, to] of edits) {
        if (!contents.includes(from)) throw new Error("the variant finds nothing to replace");
        contents = contents.replace(from, to);
      }
      return { contents, loader: "ts" };
    });
  } }];
  const bundle = await esbuild.build({ plugins, ...pageBundleOptions({ highlightLanguages: highlightLanguageNames(), minify: true }),
    absWorkingDir: root, write: false, logLevel: "silent" });
  const value = {
    bundle: bundle.outputFiles[0].text,
    PreviewManager: out("src/session/previewManager").PreviewManager,
    createMemoryDocumentStore: out("src/host-memory/memoryDocumentStore").createMemoryDocumentStore,
    createNodeFileSystem: out("src/node-services/nodeFileSystem").createNodeFileSystem,
    nodeRenderQueues: out("src/node-services/build/buildQueue").nodeRenderQueues,
    nodeLinkedTargetWatcher: out("src/node-services/linkedTargetWatch").nodeLinkedTargetWatcher,
    nodeHostPaths: out("src/node-services/paths").nodeHostPaths,
    nodeSchemaFiles: out("src/node-services/schemaFiles").nodeSchemaFiles,
    ...out("test/probe/perf547Document"),
    fakeAssetResolver: out("test/shared/fakeAssets").fakeAssetResolver,
  };
  trees.set(root, value);
  return value;
}

async function session(browser, root, errors) {
  const t = await tree(root);
  const dir = fs.realpathSync(fs.mkdtempSync(path.join(TMP, "live-")));
  const workspace = path.join(dir, "workspace");
  const files = t.perf547Document();
  for (const [relative, content] of Object.entries(files)) {
    fs.mkdirSync(path.dirname(path.join(workspace, relative)), { recursive: true });
    fs.writeFileSync(path.join(workspace, relative), content);
  }
  const documentPath = path.join(workspace, t.PERF547_FILE);
  const markdown = files[t.PERF547_FILE];
  fs.mkdirSync(path.join(dir, "out", "bundle"), { recursive: true });
  fs.writeFileSync(path.join(dir, "out", "bundle", "preview.js"), t.bundle);
  const store = t.createMemoryDocumentStore();
  // as in VS Code, the id of a path is the id of its open document (the memory store spells a Windows path otherwise)
  store.idOf = (p) => pathToFileURL(p).toString();
  const documentId = pathToFileURL(documentPath).toString();
  const document = store.add(documentId, markdown, documentPath);
  const folder = { path: workspace, name: "ws", id: pathToFileURL(workspace).toString() };
  const anything = () => new Proxy({}, { get: (_t, name) => (name === "then" ? undefined : () => Promise.resolve(undefined)) });
  const at = markdown.lastIndexOf(" closes this part");
  const committed = GIT === "dirty" ? markdown.slice(0, at) + " ended this part" + markdown.slice(at + " closes this part".length) : markdown;
  const host = {
    capabilities: { undo: true, save: true, processes: false, watch: true, editorPairing: false, trust: true },
    documents: store,
    files: t.createNodeFileSystem(),
    schemaFiles: t.nodeSchemaFiles,
    paths: t.nodeHostPaths,
    renderQueues: t.nodeRenderQueues,
    linkedTargets: t.nodeLinkedTargetWatcher,
    settings: { section: () => ({ get: (_key, fallback) => fallback }), onDidChange: noEvent },
    workspace: { trusted: true, folders: () => [folder] },
    ui: anything(),
    vcs: { headText: async () => (GIT ? { commit: "0000000000000000000000000000000000000001", text: committed } : undefined),
      userName: async () => "Ada", watchHead: () => (GIT ? noEvent() : undefined) },
    diagnostics: { create: () => ({ set() {}, has: () => false, delete() {}, dispose() {} }) },
    logger: { error: (...a) => errors.push(a.map(String).join(" ")), warn() {}, info() {} },
    watcher: { watch: () => ({ onDidChange: noEvent, onDidCreate: noEvent, onDidDelete: noEvent, dispose() {} }) },
    processes: anything(),
    navigation: anything(),
    editors: { active: () => undefined, visible: () => [] },
    theme: { kind: 1 },
  };
  const manager = new t.PreviewManager(host, { lockNewPanelGroup: () => Promise.resolve(false), release() {} });
  store.onDidChange((event) => manager.events.onDocumentChanged(event));

  const page = await browser.newPage({ viewport: VIEWPORT, deviceScaleFactor: 1 });
  page.on("pageerror", (e) => errors.push(String(e)));

  const state = { loads: 0, last: Date.now(), traffic: [], calls: [], busy: 0, recording: false };
  const touch = (direction, type) => { state.last = Date.now(); if (state.recording) state.traffic.push(`${direction}:${type}`); };
  let receive;
  let chain = Promise.resolve();
  let html = "";
  const assets = t.fakeAssetResolver({ cspSource: "file:", url: (p) => pathToFileURL(p).href, extensionRoot: dir });
  const panel = {
    visible: true, active: true, column: 1, title: "", cspSource: "file:", bundleRoot: undefined,
    assets: { ...assets, bundleUri: (...s) => (s[0] === "preview.js" ? assets.bundleUri(...s) : undefined) },
    setResourceRoots() {},
    get html() { return html; },
    set html(value) {
      if (value === html) return;
      html = value;
      if (!value.includes("sphinx-myst-preview-content")) return;
      const file = path.join(dir, `page${++state.loads}.html`);
      fs.writeFileSync(file, value);
      touch("host>page", "html-document");
      chain = chain.then(() => page.goto(pathToFileURL(file).href));
    },
    postMessage(message) {
      const data = JSON.parse(JSON.stringify(message));
      touch("host>page", data.type);
      chain = chain.then(() => page.evaluate((m) => {
        performance.mark(`msg:${m.type}`);
        window.dispatchEvent(new MessageEvent("message", { data: m }));
      }, data)).catch((e) => errors.push(String(e)));
      return Promise.resolve(true);
    },
    reveal() {}, dispose() {},
    onDidReceiveMessage: (listener) => { receive = listener; return noEvent(); },
    onDidChangeViewState: noEvent, onDidChangeLayout: noEvent, onDidDispose: noEvent,
  };
  await page.exposeFunction("__toHost", (message) => { touch("page>host", message.type); receive(message); });
  await page.addInitScript(() => {
    const posted = [];
    Object.assign(window, { __posted: posted, acquireVsCodeApi: () => ({ getState: () => ({ viewToolbarHintShown: true }), setState: () => undefined,
      postMessage: (m) => { posted.push(m); window.__toHost(m); } }) });
  });

  // host-side clocks around the code that produces what the page receives
  const clock = (owner, name, label) => {
    const original = owner[name];
    if (typeof original !== "function") throw new Error(`no ${label} to time in ${root}`);
    owner[name] = function timed(...args) {
      const started = performance.now();
      state.busy += 1;
      const done = () => { state.busy -= 1; state.last = Date.now(); if (state.recording) state.calls.push({ label, ms: performance.now() - started }); };
      let result;
      try { result = original.apply(owner, args); } catch (error) { done(); throw error; }
      if (result && typeof result.then === "function") return result.then((v) => { done(); return v; }, (e) => { done(); throw e; });
      done();
      return result;
    };
  };
  clock(manager.sharedRenders, "acquire", "render");
  clock(manager.rendering, "showPreview", "show");
  clock(manager.comments, "post", "threads");
  clock(manager.comments, "handleCreate", "create");

  if (WIDTH === "auto") {
    for (const [key, value] of [["widthMode", "auto"], ["toc", false], ["toolbarCollapsed", true]]) manager.choices.setViewPreference(key, value);
  }
  const preview = manager.createSession(panel, document, folder);
  await manager.requestDocument(preview, document);

  const settle = async () => {
    const limit = Date.now() + 60000;
    for (;;) {
      await sleep(100);
      await chain;
      if (state.busy === 0 && Date.now() - state.last >= QUIET_MS) {
        const running = await page.evaluate(() => document.getAnimations().filter((a) => a.playState === "running").length);
        if (running === 0) return;
      }
      if (Date.now() > limit) throw new Error("the page did not come to rest: " + errors.join("; "));
    }
  };
  const close = async () => {
    await chain.catch(() => undefined);
    await page.close();
    manager.disposeAll(false);
    fs.rmSync(dir, { recursive: true, force: true, maxRetries: 5 });
  };
  return { t, page, store, document, preview, manager, markdown, workspace, documentPath, state, settle, close };
}

function union(intervals) {
  intervals.sort((a, b) => a[0] - b[0]);
  let total = 0;
  let end = -Infinity;
  for (const [from, to] of intervals) {
    if (to <= end) continue;
    total += to - Math.max(from, end);
    end = to;
  }
  return total;
}

const cpuTimes = () => os.cpus().reduce((sum, c) => ({ idle: sum.idle + c.times.idle,
  all: sum.all + c.times.user + c.times.nice + c.times.sys + c.times.idle + c.times.irq }), { idle: 0, all: 0 });

async function measure(browser, kind, mode) {
  const errors = [];
  const s = await session(browser, TREE[kind], errors);
  const { page, state } = s;
  try {
    await page.waitForFunction((w) => document.documentElement.getAttribute("data-sphinx-preview-width") === w, WIDTH === "auto" ? "auto" : "margin", { timeout: 60000 });
    await page.waitForFunction(() => [...document.images].every((i) => i.complete), undefined, { timeout: 60000 });
    await page.waitForFunction((w) => document.querySelectorAll("mark[data-okf-comment-thread]").length >= w, s.t.PERF547_SHAPE.threads, { timeout: 60000 });
    await s.settle();
    if (mode === "on") {
      await page.click("[data-sphinx-preview-edit-toggle]");
      await page.waitForFunction(() => document.documentElement.getAttribute("data-sphinx-preview-edit-mode") === "on", undefined, { timeout: 30000 });
      await s.settle();
    }
    // The same paragraph for every case: scrolled to the middle, a few words of its last text node selected.
    const marker = await page.evaluate(() => {
      const paragraph = [...document.querySelectorAll("#sphinx-myst-preview-content p")]
        .filter((c) => !c.closest("table, blockquote, li, [data-okf-properties]") && (c.textContent ?? "").length > 200)[1];
      const text = [...paragraph.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim() !== "").pop();
      paragraph.scrollIntoView({ block: "center", behavior: "instant" });
      const range = document.createRange();
      range.setStart(text, 10);
      range.setEnd(text, 29);
      window.getSelection().removeAllRanges();
      window.getSelection().addRange(range);
      return /marker\d+alpha/.exec(paragraph.textContent)?.[0];
    });
    if (!marker) throw new Error("the paragraph holds no marker");
    if (WARM) {
      const far = s.markdown.lastIndexOf(" closes this part", s.markdown.lastIndexOf(" closes this part") - 1);
      await s.store.applyEdits(s.document, [{ start: far, end: far + " closes this part".length, text: " ceases this part" }]);
      await sleep(300);
      await s.settle();
    }
    const save = kind === "a" || kind === "a2" || kind === "b";
    if (save) {
      await page.click("[data-okf-comment-create]", { timeout: 30000 });
      await page.fill("[data-okf-comment-compose-input]", "Lorem ipsum review comment.");
    } else {
      await page.evaluate(() => window.getSelection().removeAllRanges());
    }
    await s.settle();
    const marksBefore = await page.evaluate(() => document.querySelectorAll("mark[data-okf-comment-thread]").length);
    const loadsBefore = state.loads;

    const cpuBefore = cpuTimes();
    await browser.startTracing(page, { categories: ["toplevel", "devtools.timeline", "disabled-by-default-devtools.timeline", "blink.user_timing"] });
    let buffer;
    try {
      state.recording = true;
      await page.evaluate(() => { performance.mark("measure:start"); });
      state.last = Date.now();
      if (save) {
        await page.click("[data-okf-comment-compose-save]");
      } else if (kind !== "idle") {
        const at = s.markdown.indexOf(" closes this part", s.markdown.indexOf(marker));
        const applied = await s.store.applyEdits(s.document, [{ start: at, end: at + " closes this part".length, text: " finishes this part" }]);
        if (!applied) throw new Error("the word edit was not applied");
      }
      await s.settle();
      await page.evaluate(() => { performance.mark("measure:end"); });
    } finally {
      state.recording = false;
      buffer = await browser.stopTracing();
    }

    const cpuAfter = cpuTimes();
    const cpuBusy = 1 - (cpuAfter.idle - cpuBefore.idle) / Math.max(1, cpuAfter.all - cpuBefore.all);

    // checks: the action did what it names
    const marksAfter = await page.evaluate(() => document.querySelectorAll("mark[data-okf-comment-thread]").length);
    const composeOpen = await page.evaluate(() => document.querySelector("[data-okf-comment-compose]") !== null);
    const wordShown = await page.evaluate(() => document.getElementById("sphinx-myst-preview-content").textContent.includes(" finishes this part"));
    const text = s.document.getText();
    const sidecar = JSON.parse(fs.readFileSync(s.documentPath.replace(/\.md$/u, ".comments.json"), "utf8")).threads.length;
    const check = { marksBefore, marksAfter, composeOpen, wordShown, documentChanged: text !== s.markdown,
      newLines: text.split("\n").length - s.markdown.split("\n").length, sidecarThreads: sidecar, reloads: state.loads - loadsBefore };
    const bad = [];
    if (check.reloads !== 0) bad.push("full reload");
    if (save && (marksAfter !== marksBefore + 1 || composeOpen)) bad.push("no new highlight");
    if ((kind === "a" || kind === "a2") && !(check.documentChanged && sidecar === 9)) bad.push("head save did not write the document");
    if (kind === "b" && !(!check.documentChanged && sidecar === 10)) bad.push("base save did not write the JSON file");
    if ((kind === "c" || kind === "c2" || kind === "chead") && !(wordShown && marksAfter === marksBefore)) bad.push("word edit not shown");
    if (bad.length || errors.length) throw new Error(`${kind} ${mode}: ${bad.concat(errors).join("; ")} ${JSON.stringify(check)}`);

    const events = JSON.parse(buffer.toString("utf8")).traceEvents;
    const start = events.find((e) => e.name === "measure:start");
    const end = events.find((e) => e.name === "measure:end");
    const mine = events.filter((e) => e.pid === start.pid && e.tid === start.tid && e.ts >= start.ts && e.ts <= end.ts).sort((a, b) => a.ts - b.ts);
    const complete = mine.filter((e) => e.ph === "X" && e.dur !== undefined);
    const tasks = complete.filter((e) => e.name === "RunTask" || e.name === "ThreadControllerImpl::RunTask");
    if (!tasks.length) throw new Error("no task events in the trace");
    const ms = (list) => union(list.map((e) => [e.ts, e.ts + e.dur])) / 1000;
    const count = (e) => e.args?.elementCount ?? e.args?.endData?.elementCount ?? 0;
    const passes = mine.filter((e) => e.name === "UpdateLayoutTree" && count(e) > 0);
    // elements by the last host message delivered before the pass
    const marks = mine.filter((e) => /^msg:/.test(e.name));
    const byMessage = {};
    for (const p of passes) {
      const last = marks.filter((m) => m.ts <= p.ts).pop();
      const key = last ? last.name.slice(4) : "(before any host message)";
      byMessage[key] = (byMessage[key] ?? 0) + count(p);
    }
    const calls = {};
    for (const c of state.calls) {
      const entry = (calls[c.label] ??= { n: 0, ms: 0 });
      entry.n += 1;
      entry.ms += c.ms;
    }
    const get = (label) => calls[label]?.ms ?? 0;
    // At the base the create handler posts the threads itself: the post is a thread read, not part of the write.
    const write = save ? Math.max(0, get("create") - (kind === "b" ? get("threads") : 0)) : 0;
    return {
      kind, mode, git: GIT, warm: WARM, variant: VARIANT, width: WIDTH, cpuBusy: Math.round(cpuBusy * 100) / 100,
      elements: passes.reduce((sum, p) => sum + count(p), 0), passes: passes.length, largest: Math.max(0, ...passes.map(count)), byMessage,
      pageMs: ms(tasks), styleMs: ms(complete.filter((e) => e.name === "UpdateLayoutTree")), layoutMs: ms(complete.filter((e) => e.name === "Layout")),
      renderMs: get("render") + get("show"), threadsMs: get("threads"), writeMs: write,
      calls: Object.fromEntries(Object.entries(calls).map(([k, v]) => [k, v.n])),
      messages: state.traffic, check,
    };
  } finally {
    await s.close();
  }
}

async function main() {
  const browser = await chromium.launch();
  try {
    // warm-up, discarded: module loading, JIT and the renderer's caches of both trees
    for (const kind of CASES) await measure(browser, kind, MODES[0]);
    const first = Number(process.env.PROBE_FIRST || 0);
    for (let rep = first; rep < first + REPS; rep += 1) {
      for (const mode of MODES) {
        const order = CASES.map((_, i) => CASES[(i + rep) % CASES.length]);
        for (const kind of order) {
          const row = await measure(browser, kind, mode);
          fs.appendFileSync(OUT, JSON.stringify({ rep, ...row }) + "\n");
          console.log(`rep ${rep} ${mode.padEnd(3)} ${kind.padEnd(5)} elements ${String(row.elements).padStart(6)} page ${row.pageMs.toFixed(1)} ms host render ${row.renderMs.toFixed(1)} threads ${row.threadsMs.toFixed(1)} write ${row.writeMs.toFixed(1)} cpu ${row.cpuBusy}`);
        }
      }
    }
    console.log("chromium " + browser.version());
  } finally {
    await browser.close();
  }
}

main().then(() => process.exit(0), (e) => { console.error(e); process.exit(1); });
