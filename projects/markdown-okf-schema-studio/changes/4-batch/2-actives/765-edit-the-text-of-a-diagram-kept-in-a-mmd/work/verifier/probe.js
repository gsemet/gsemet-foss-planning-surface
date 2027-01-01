"use strict";
// Real-flow probe of CR 765 (Verifier): the built preview page in Chromium, whose messages are handled by the
// real PreviewManager over real files on disk and the memory document store; the boot context of the page is
// the one the real rendering.ts builds from the host. Needs `npm run compile && npm run bundle` in <worktree>.
// Run: node probe.js <worktree> <new empty folder>
const path = require("node:path");
const fs = require("node:fs");
const assert = require("node:assert/strict");
const { pathToFileURL } = require("node:url");
const { createRequire } = require("node:module");

const wt = path.resolve(process.argv[2]);
const flowRoot = path.resolve(process.argv[3]);
const out = (p) => require(path.join(wt, "out", p));
const wreq = createRequire(path.join(wt, "package.json"));
const { chromium } = wreq("playwright-core");
const { buildPage, openPage, drawn, TIMEOUT_MS } = out("test/page/chromiumPage.js");
const { PreviewManager } = out("src/session/previewManager.js");
const { PreviewSession } = out("src/session/previewSession.js");
const { nodeHostPorts } = out("test/session/nodeHostPorts.js");
const { createMemoryDocumentStore } = out("src/host-memory/memoryDocumentStore.js");
const { createNodeFileSystem } = out("src/node-services/nodeFileSystem.js");
const { renderPreviewSource } = out("src/core/render/renderPipeline.js");
const { DEFAULT_PREVIEW_CONFIGURATION } = out("src/core/configuration/previewConfiguration.js");
const { planContentPatch } = out("src/core/preview/contentPatch.js");
const { readDiagram } = out("src/core/comments/readDiagram.js");
const { diagramTargetOf } = out("src/core/comments/diagramTarget.js");
const { markerText, serializeThreadBlock } = out("src/core/comments/inFileFormat.js");
const { readThreadSource } = out("src/core/comments/inFileSource.js");

const ENGINES = "http://engines.test";
const FIELD = "[data-okf-diagram-text-field]";
const INPUT = `${FIELD} input`;
const REASON = "[data-okf-diagram-text-reason]";
const HOVER = "[data-okf-comment-pick-outline][data-okf-comment-pick-state=\"hover\"]";
const BOM = "\uFEFF";
const BOX_A = 0.1, ARROW = 0.52;
const CHART = "flowchart LR\n  A[Stored] -->|sends| B[Kept]\n";

let browser;
let failed = 0;
let counter = 0;
const log = (line) => console.log(line);
async function check(name, run) {
  try {
    const note = await run();
    log(`PASS ${name}${note ? `\n     ${note}` : ""}`);
  } catch (error) {
    failed += 1;
    log(`FAIL ${name}\n     ${String(error && error.stack || error).split("\n").slice(0, 12).join("\n     ")}`);
  }
}
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const settleHost = async () => { for (let i = 0; i < 30; i += 1) await new Promise((r) => setImmediate(r)); };

/** A fresh folder with the document and its diagram files, a host over them, and the page opened on it. */
async function session(markdown, files, options = {}) {
  counter += 1;
  const ws = path.join(flowRoot, `ws${String(counter).padStart(2, "0")}`);
  fs.mkdirSync(ws, { recursive: true });
  const docPath = path.join(ws, "doc.md");
  fs.writeFileSync(docPath, markdown);
  for (const [name, text] of Object.entries(files)) {
    fs.mkdirSync(path.dirname(path.join(ws, name)), { recursive: true });
    fs.writeFileSync(path.join(ws, name), text);
  }
  const nodeFiles = createNodeFileSystem();
  const decoder = new TextDecoder("utf-8", { ignoreBOM: true });
  const marked = new Set();
  // As VS Code: a document holds no byte order mark, and its save writes back the one the file had.
  const store = createMemoryDocumentStore({
    load: async (id) => {
      const at = store.pathOf(id);
      const text = decoder.decode(await nodeFiles.readFile(at));
      if (text.startsWith(BOM)) marked.add(path.resolve(at));
      return text.replace(/^\uFEFF/u, "");
    },
    write: async (document) => {
      fs.writeFileSync(document.path, (marked.has(path.resolve(document.path)) ? BOM : "") + document.getText());
    },
  });
  if (markdown.startsWith(BOM)) marked.add(docPath);
  const document = store.add(store.idOf(docPath), markdown.replace(/^\uFEFF/u, ""), docPath);
  const warnings = [];
  const hooks = { refuse: false };
  const documents = Object.assign(Object.create(store), {
    applyEdits: (...args) => (hooks.refuse ? Promise.resolve(false) : store.applyEdits(...args)),
  });
  const host = {
    ...nodeHostPorts,
    capabilities: { save: options.save !== false },
    files: nodeFiles,
    documents,
    theme: { kind: 1 },
    settings: { section: () => ({ get: (_key, fallback) => fallback, inspect: () => undefined }) },
    vcs: { userName: () => Promise.resolve("Reader") },
    paths: { ...nodeHostPorts.paths, userName: () => "Reader" },
    workspace: { trusted: true },
    logger: { error: (...a) => log(`     host error ${a.join(" ")}`), warn: () => {}, info: () => {} },
    ui: { showWarning: (message) => { warnings.push(message); return Promise.resolve(); } },
  };
  const groups = { lockNewPanelGroup: () => Promise.resolve(false), release: () => undefined };
  const manager = new PreviewManager(host, groups);
  const toPage = [];
  const preview = new PreviewSession({
    panel: { postMessage: (message) => { toPage.push(message); return Promise.resolve(true); } },
    followsActiveEditor: false, document, documentUri: document.id, workspaceRoot: ws, sessionRoots: [],
    navigationRoots: [], workspaceFolder: undefined, restrictedReads: options.restrictedReads === true, webview: {},
    states: {}, state: undefined, status: "success", configuration: {}, plantUmlConfiguration: {},
    plantUmlEngineSettings: {}, frontmatterConfiguration: {}, rootSources: { bundleRoot: "user", projectRoot: "user" },
    settingsDiagnostics: [],
  });
  preview.page.readyRequestId = 1;
  manager.live.add(preview);
  manager.rendering.refreshPreviewDocument = () => Promise.resolve();

  const configuration = { ...DEFAULT_PREVIEW_CONFIGURATION, ...(options.configuration || {}) };
  /** Renders the document as it is now: the stage of the host, and the page the host would build. */
  const render = async (beside) => {
    const text = document.getText();
    const source = await renderPreviewSource(
      { text, documentPath: docPath, workspaceRoot: ws, restrictedReads: options.restrictedReads === true }, nodeFiles);
    preview.stage = { activeDocumentIdentity: document.id, activeDocumentRevision: document.revision, requestId: 1,
      activeDocumentPath: docPath, diagramFiles: source.diagramFiles };
    const context = manager.rendering.runtimeContext(preview.stage, undefined, configuration);
    const pagePath = await buildPage(text, undefined, beside || path.join(ws, "x.html"), {}, undefined,
      { context, engines: ENGINES });
    // buildPage renders doc.md's text; it writes nothing over the document or the diagrams.
    return { pagePath, context };
  };
  const first = await render();
  const page = await openPage(browser, first.pagePath, async (tab) => {
    await tab.route(`${ENGINES}/**`, (route) => route.fulfill({
      path: path.join(wt, "out", "bundle", new URL(route.request().url()).pathname),
      headers: { "access-control-allow-origin": "*", "content-type": "text/javascript" },
    }));
  });
  page.on("pageerror", (error) => log(`     PAGE ERROR ${error.message}`));
  page.on("console", (message) => { if (message.type() === "error") log(`     CONSOLE ${message.text().slice(0, 300)}`); });
  const t = { ws, docPath, store, document, manager, preview, page, warnings, hooks, toPage, render,
    context: first.context, pagePath: first.pagePath,
    read: (name) => fs.readFileSync(path.join(ws, name)),
    posted: () => page.evaluate(() => window.__posted),
    images: options.images };
  await still(t);
  return t;
}

async function still(t) {
  const { page } = t;
  const shot = path.join(t.ws, "not-drawn.png");
  const guard = setTimeout(() => page.screenshot({ path: shot }).catch(() => {}), 20000);
  await page.waitForFunction(() => {
    const all = Array.from(document.querySelectorAll(".myst-diagram img"));
    return all.length > 0 && all.every((image) => image.complete && image.naturalWidth > 0);
  }, undefined, { timeout: TIMEOUT_MS }).finally(() => clearTimeout(guard));
  for (let step = 0, last = "", same = 0; step < 100 && same < 5; step += 1) {
    await page.waitForTimeout(100);
    const now = await page.evaluate(() => JSON.stringify(Array.from(document.querySelectorAll(".myst-diagram img"),
      (e) => e.getBoundingClientRect())));
    same = now === last ? same + 1 : 0;
    last = now;
  }
}
const settle = async (page) => { await drawn(page); await page.waitForTimeout(80); };
async function point(t, rank, across, down = 0.5) {
  const picture = t.page.locator(".myst-diagram img").nth(rank);
  await picture.evaluate((image) => image.scrollIntoView({ block: "center" }));
  await settle(t.page);
  const box = await picture.boundingBox();
  return { x: box.x + box.width * across, y: box.y + box.height * down };
}
async function doubleClickAt(t, where) {
  await t.page.waitForTimeout(600);
  await t.page.mouse.dblclick(where.x, where.y);
  await settle(t.page);
}
const doubleClick = async (t, rank, across) => doubleClickAt(t, await point(t, rank, across));
const fields = (t) => t.page.locator(FIELD).count();
const links = async (t) => (await t.posted()).filter((m) => m.type === "previewLink").length;

/** Enter on the open field, the page's request handled by the real session, its answer sent back to the page. */
async function enter(t, text, between) {
  const before = (await t.posted()).filter((m) => m.type === "previewDiagramTextEdit").length;
  await t.page.fill(INPUT, text);
  if (between) await between(t);
  await t.page.press(INPUT, "Enter");
  await settle(t.page);
  const requests = (await t.posted()).filter((m) => m.type === "previewDiagramTextEdit");
  if (requests.length === before) return { sent: false, reason: await reasonOf(t) };
  const request = requests[requests.length - 1];
  const from = t.toPage.length;
  await t.manager.handlePageMessage(t.preview, request);
  for (let i = 0; i < 100 && !t.toPage.slice(from).some((m) => m.type === "previewDiagramTextEditResult"); i += 1) {
    await sleep(20);
  }
  await settleHost();
  const answers = t.toPage.slice(from).filter((m) => m.type === "previewDiagramTextEditResult");
  assert.equal(answers.length, 1, `one answer, got ${JSON.stringify(t.toPage.slice(from).map((m) => m.type))}`);
  await t.page.evaluate((data) => window.dispatchEvent(new MessageEvent("message", { data })), answers[0]);
  await settle(t.page);
  return { sent: true, request, answer: answers[0], reason: await reasonOf(t) };
}
const reasonOf = async (t) => ((await t.page.locator(REASON).count()) ? t.page.locator(REASON).innerText() : "");

/** The only differing region of two texts. */
function changed(before, after) {
  let start = 0;
  while (start < before.length && start < after.length && before[start] === after[start]) start += 1;
  let end = 0;
  while (end < before.length - start && end < after.length - start
    && before[before.length - 1 - end] === after[after.length - 1 - end]) end += 1;
  return [before.slice(start, before.length - end), after.slice(start, after.length - end)];
}
const done = (t) => t.page.context().close();

const element = (chart, wanted) => {
  const found = readDiagram(chart.replace(/^\uFEFF/u, "").replace(/\r\n/gu, "\n")).elements
    .filter((one) => (wanted === "arrow" ? one.element === "arrow" : one.id === wanted))[0];
  assert.ok(found, wanted);
  return found;
};

async function forms() {
  const documentText = [
    "# Review", "",
    "````{note}", "```{mermaid} flow.mmd", ":caption: In a note", "```", "````", "",
    "![Angle](<my flow.mmd>)", "",
    "![Encoded](sub/my%20flow.mmd)", "",
    "```{image} flow.mmd", "```", "",
    "```{figure} flow.mmd", "The flow.", "```", "",
    "> ![Quoted](./flow.mmd)", "",
    "- ![Listed](flow.mmd)", "",
  ].join("\n");
  const names = ["directive in a note", "image link with <a space>", "image link with %20, in a folder",
    "{image}", "{figure}", "image link in a quote, ./", "image link in a list item"];
  const fileOf = ["flow.mmd", "my flow.mmd", "sub/my flow.mmd", "flow.mmd", "flow.mmd", "flow.mmd", "flow.mmd"];
  const t = await session(documentText, { "flow.mmd": CHART, "my flow.mmd": CHART, "sub/my flow.mmd": CHART });
  await check("boot context of a host that saves files carries diagramFileEdit (real rendering.ts)", async () => {
    assert.equal(t.context.diagramFileEdit, true);
  });
  let page = t.pagePath;
  for (let rank = 0; rank < names.length; rank += 1) {
    await check(`C1/C2 ${names[rank]}: field on the box, Enter writes ${fileOf[rank]} and nothing else`, async () => {
      const file = fileOf[rank];
      const before = t.read(file).toString("utf8");
      const others = ["flow.mmd", "my flow.mmd", "sub/my flow.mmd", "doc.md"].filter((n) => n !== file);
      const kept = others.map((n) => t.read(n));
      await doubleClick(t, rank, BOX_A);
      assert.equal(await fields(t), 1, "a field");
      const prefilled = await t.page.inputValue(INPUT);
      const result = await enter(t, `Form ${rank}`);
      assert.equal(result.answer.ok, true, JSON.stringify(result.answer));
      assert.equal(await fields(t), 0, "the field closes");
      const after = t.read(file).toString("utf8");
      const [old, next] = changed(before, after);
      assert.equal(after.replace(`Form ${rank}`, prefilled), before);
      others.forEach((n, i) => assert.deepEqual(t.read(n), kept[i], `${n} unchanged`));
      // The next render, as the host's watcher would send it.
      const { pagePath } = await t.render(path.join(t.ws, "y.html"));
      await t.page.goto(pathToFileURL(pagePath).href);
      await still(t);
      page = pagePath;
      return `prefilled ${JSON.stringify(prefilled)}; file changed ${JSON.stringify(old)} -> ${JSON.stringify(next)}`;
    });
  }
  await done(t);
}

async function bytesAndThreads() {
  const chart = `${BOM}---\r\ntitle: Flow\r\n---\r\n%%{init: {'theme':'neutral'}}%%\r\n%% kept [Stored] |sends|\r\n`
    + "flowchart LR\r\n  A[Stored] -->|sends| B[Kept]\r\n%% Stored\r\n";
  const comment = (n) => ({ id: `c_1f2e3d4${n}`, author: "Ada", createdAt: "2026-12-30T10:00:00.000Z", body: "Why?" });
  const plain = chart.replace(/^\uFEFF/u, "").replace(/\r\n/gu, "\n");
  const documentText = `${BOM}` + [
    "# T", "", markerText("t_9c8d7e61", "start"), markerText("t_9c8d7e62", "start"), "", "```{mermaid} ./flow.mmd", "```", "",
    markerText("t_9c8d7e62", "end"), markerText("t_9c8d7e61", "end"), "", "![Same](flow.mmd)", "",
    serializeThreadBlock("t_9c8d7e61", false, [comment(1)], "\n", diagramTargetOf(element(plain, "A"), 1)), "",
    serializeThreadBlock("t_9c8d7e62", false, [comment(2)], "\n", diagramTargetOf(element(plain, "arrow"), 1)), "",
  ].join("\n").replace(/\n/gu, "\r\n");
  const t = await session(documentText, { "flow.mmd": chart });
  const targets = async () => (await readThreadSource(t.document.getText())).threads
    .map((thread) => `${thread.id}:${thread.target && thread.target.text}:${thread.reason || "attached"}`).join(" ");
  log(`     threads before: ${await targets()}`);
  for (const [across, word, label, fresh, rank] of [[BOX_A, "box", "Stored", "Saved", 1], [ARROW, "arrow", "sends", "gives", 1]]) {
    await check(`C2/S3 ${word} of a CRLF+BOM+frontmatter+comments file, edited through the image link: bytes and threads`, async () => {
      const before = t.read("flow.mmd").toString("utf8");
      const docBefore = t.document.getText();
      const appliedBefore = t.store.applied.length;
      // The frontmatter title stands above the chart: its boxes are lower in the picture.
      await doubleClickAt(t, await point(t, rank, across, 0.74));
      if (!(await fields(t))) {
        await t.page.screenshot({ path: path.join(t.ws, `debug-${word}.png`) });
        log(`     debug: ${JSON.stringify(await t.page.evaluate(() => ({ imgs: Array.from(document.querySelectorAll(".myst-diagram img"), (e) => { const r = e.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; }), types: window.__posted.map((m) => m.type), marks: document.querySelectorAll("[data-okf-comment-element]").length })))} ${JSON.stringify(t.context)}`);
      }
      assert.equal(await fields(t), 1, "a field");
      assert.equal(await t.page.inputValue(INPUT), label);
      const result = await enter(t, fresh);
      assert.equal(result.answer.ok, true, JSON.stringify(result.answer));
      const after = t.read("flow.mmd").toString("utf8");
      const expected = before.replace(word === "box" ? "  A[Stored]" : "-->|sends| B[Kept]",
        word === "box" ? "  A[Saved]" : "-->|gives| B[Kept]");
      assert.deepEqual(Buffer.from(after), Buffer.from(expected));
      assert.deepEqual(t.read("doc.md"), Buffer.from(documentText), "the document on disk is not saved");
      const steps = t.store.applied.slice(appliedBefore)
        .map(({ id, options }) => `${path.basename(t.store.pathOf(id))}${options && options.ownUndoStep ? "(own undo step)" : ""}`);
      assert.deepEqual(steps, ["flow.mmd(own undo step)", "doc.md(own undo step)"]);
      assert.equal(t.document.isDirty, true);
      assert.equal(t.store.get(t.store.idOf(path.join(t.ws, "flow.mmd"))).isDirty, false, "diagram saved");
      const [old, next] = changed(docBefore, t.document.getText());
      assert.deepEqual(t.warnings, []);
      const { pagePath } = await t.render(path.join(t.ws, "y.html"));
      await t.page.goto(pathToFileURL(pagePath).href);
      await still(t);
      return `applied: ${steps.join(", ")}; document changed ${JSON.stringify(old)} -> ${JSON.stringify(next)}; threads now: ${await targets()}`;
    });
  }
  await done(t);
}

async function shownTwice() {
  const documentText = "```{mermaid} flow.mmd\n```\n\n![Again](./flow.mmd)\n";
  const t = await session(documentText, { "flow.mmd": CHART });
  await check("C6 no field until the new drawing; then both places open with the new text (content patch)", async () => {
    await doubleClick(t, 0, BOX_A);
    const result = await enter(t, "Renamed");
    assert.equal(result.answer.ok, true);
    for (const rank of [0, 1]) {
      await doubleClick(t, rank, BOX_A);
      assert.equal(await fields(t), 0, `place ${rank}: no field before the new drawing`);
      await t.page.press("body", "Escape");
    }
    const old = fs.readFileSync(t.pagePath, "utf8");
    const { pagePath } = await t.render(path.join(t.ws, "y.html"));
    const patch = planContentPatch(old, fs.readFileSync(pagePath, "utf8"));
    assert.ok(patch);
    await t.page.evaluate((contentHtml) => {
      const ready = window.__posted.find((m) => m.type === "previewReady");
      window.dispatchEvent(new MessageEvent("message", { data: {
        type: "previewContentPatch", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
        next: { revision: ready.revision, requestId: ready.requestId + 1 }, status: "success", label: "ok", diagnostics: [], contentHtml,
      } }));
    }, patch.contentHtml);
    t.preview.stage.requestId += 1;
    t.preview.page.readyRequestId = t.preview.stage.requestId;
    await still(t);
    await doubleClick(t, 1, BOX_A);
    assert.equal(await t.page.inputValue(INPUT), "Renamed");
    const second = await enter(t, "Twice");
    assert.equal(second.answer && second.answer.ok, true, JSON.stringify(second));
    assert.equal(t.read("flow.mmd").toString(), CHART.replace("A[Stored]", "A[Twice]"));
    return "both places: no field after the write; after the patch the second place opens with \"Renamed\" and writes again";
  });
  await done(t);
}

async function refusals() {
  const STALE = /The preview is out of date\. Try again once it has refreshed\./;
  const cases = [
    ["unsaved changes", /^Save or revert the changes of flow\.mmd before editing its text here\.$/, "New", async (t) => {
      const file = await t.store.open(t.store.idOf(path.join(t.ws, "flow.mmd")));
      await t.store.applyEdits(file, [{ start: file.getText().length, end: file.getText().length, text: "%% unsaved\n" }]);
    }],
    ["file changed on disk under the open field", STALE, "New", (t) => fs.writeFileSync(path.join(t.ws, "flow.mmd"), `${CHART}%% more\n`)],
    ["file gone under the open field", STALE, "New", (t) => fs.unlinkSync(path.join(t.ws, "flow.mmd"))],
    ["document changed under the open field", STALE, "New", (t) => t.store.applyEdits(t.document, [{ start: 0, end: 0, text: "\n" }])],
    ["empty text", /^The text cannot be empty\.$/, "   "],
    ["open Markdown edit", /^Save or cancel the open Markdown edit before editing a diagram text\.$/, "New",
      (t) => { t.preview.edits.active = { editId: "e1" }; }],
    ["VS Code did not apply", /^VS Code could not apply the diagram edit\.$/, "New", (t) => { t.hooks.refuse = true; }],
  ];
  for (const [what, message, text, between] of cases) {
    await check(`C3 refusal: ${what}`, async () => {
      const t = await session("# T\n\n```{mermaid} flow.mmd\n```\n", { "flow.mmd": CHART });
      await doubleClick(t, 0, BOX_A);
      let file, doc;
      const snapshot = () => {
        file = fs.existsSync(path.join(t.ws, "flow.mmd")) ? t.read("flow.mmd") : null;
        doc = t.document.getText();
      };
      const result = await enter(t, text, async () => { if (between) await between(t); snapshot(); });
      assert.match(result.reason, message);
      assert.equal(await fields(t), 1, "the field stays");
      assert.equal(await t.page.inputValue(INPUT), text, "with its text");
      assert.deepEqual(fs.existsSync(path.join(t.ws, "flow.mmd")) ? t.read("flow.mmd") : null, file, "diagram file as it was");
      assert.equal(t.document.getText(), doc, "document as it was");
      assert.deepEqual(t.read("doc.md"), Buffer.from("# T\n\n```{mermaid} flow.mmd\n```\n"));
      await done(t);
      return `${result.sent ? "host answered" : "page refused"}: ${JSON.stringify(result.reason)}`;
    });
  }
  await check("C3 refusal: a text that would change the diagram (one label shared by two arrows)", async () => {
    const chart = "flowchart LR\n  a & b -->|x| c\n";
    const t = await session("```{mermaid} flow.mmd\n```\n", { "flow.mmd": chart });
    const found = await hoverFind(t, 0, async () => {
      await t.page.mouse.down(); await t.page.mouse.up();
      await t.page.press("body", "Escape");
    }, async (where) => {
      await doubleClickAt(t, where);
      return (await fields(t)) === 1 && (await t.page.inputValue(INPUT)) === "x";
    });
    assert.ok(found, "the field of an arrow");
    const result = await enter(t, "y");
    assert.equal(result.reason, "This text cannot be written without changing the diagram. Nothing was changed.");
    assert.equal(t.read("flow.mmd").toString(), chart);
    await done(t);
    return JSON.stringify(result.reason);
  });
  await check("C4 restricted reads: a diagram outside the folder is not drawn, and a forged request for it writes nothing", async () => {
    const t = await session("```{mermaid} flow.mmd\n```\n", { "flow.mmd": CHART }, { restrictedReads: true });
    const outside = path.join(flowRoot, "outside.mmd");
    fs.writeFileSync(outside, CHART);
    await doubleClick(t, 0, BOX_A);
    const result = await enter(t, "New");
    assert.equal(result.answer.ok, true, "inside the folder, restricted reads write");
    await t.render(path.join(t.ws, "y.html"));
    const forged = { ...result.request, revision: t.preview.stage.activeDocumentRevision, requestId: 1, text: "Forged",
      target: { ...result.request.target, file: "../outside.mmd" } };
    const from = t.toPage.length;
    await t.manager.handlePageMessage(t.preview, forged);
    await sleep(300);
    const answers = t.toPage.slice(from).filter((m) => m.type === "previewDiagramTextEditResult");
    assert.equal(fs.readFileSync(outside, "utf8"), CHART, "outside file untouched");
    await done(t);
    return `forged target file ../outside.mmd: answers ${JSON.stringify(answers.map((a) => a.reason || a.ok))}; request target keys ${Object.keys(result.request.target).join(",")}`;
  });
}

/** Moves over a grid of the picture until the pick outline shows on an element `accept` takes. */
async function hoverFind(t, rank, before, accept) {
  const picture = t.page.locator(".myst-diagram img").nth(rank);
  await picture.evaluate((image) => image.scrollIntoView({ block: "center" }));
  await settle(t.page);
  const box = await picture.boundingBox();
  const tried = new Set();
  for (let down = 0.04; down < 1; down += 0.04) {
    for (let across = 0.03; across < 1; across += 0.03) {
      const where = { x: box.x + box.width * across, y: box.y + box.height * down };
      if (where.y < 0 || where.y > 600) continue;
      await t.page.mouse.move(where.x, where.y);
      await drawn(t.page);
      const hovered = t.page.locator(HOVER).first();
      if (!(await hovered.count())) continue;
      const rect = await hovered.boundingBox();
      if (!rect) continue;
      const key = `${Math.round(rect.x)},${Math.round(rect.y)},${Math.round(rect.width)}`;
      if (tried.has(key)) continue;
      tried.add(key);
      if (await accept(where)) return where;
      await t.page.press("body", "Escape");
      await settle(t.page);
    }
  }
  return null;
}

async function types() {
  const charts = {
    "sequence.mmd": "sequenceDiagram\n  participant A as Stored\n  participant B as Kept\n  A->>B: sends\n",
    "class.mmd": "classDiagram\n  class A[\"Stored\"]\n  class B\n  A --> B : sends\n",
    "state.mmd": "stateDiagram-v2\n  state \"Stored\" as A\n  A --> B : sends\n",
    "er.mmd": "erDiagram\n  A[\"Stored\"] ||--o{ B : sends\n",
  };
  for (const [name, chart] of Object.entries(charts)) {
    for (const label of ["Stored", "sends"]) {
      await check(`C1 ${name}: field for ${JSON.stringify(label)}, Enter writes the file`, async () => {
        const t = await session(`![D](${name})\n`, { [name]: chart });
        const found = await hoverFind(t, 0, async () => {}, async (where) => {
          await doubleClickAt(t, where);
          return (await fields(t)) === 1 && (await t.page.inputValue(INPUT)) === label;
        });
        assert.ok(found, "a field with that text");
        const result = await enter(t, "Renamed");
        assert.equal(result.answer.ok, true, JSON.stringify(result.answer));
        const after = t.read(name).toString();
        assert.equal(after, chart.replace(label, "Renamed"));
        await done(t);
        return `${JSON.stringify(changed(chart, after))}`;
      });
    }
  }
}

async function offered(t) {
  const texts = new Set();
  await hoverFind(t, 0, async () => {}, async (where) => {
    await doubleClickAt(t, where);
    if (await fields(t)) texts.add(await t.page.inputValue(INPUT));
    return false;
  });
  return [...texts].sort();
}

async function parity() {
  const charts = {
    "sequence.mmd": "sequenceDiagram\n  participant A as Stored\n  participant B as Kept\n  A->>B: sends\n",
    "class.mmd": "classDiagram\n  class A[\"Stored\"]\n  class B\n  A --> B : sends\n",
    "state.mmd": "stateDiagram-v2\n  state \"Stored\" as A\n  A --> B : sends\n",
    "er.mmd": "erDiagram\n  A[Stored] ||--o{ B : sends\n",
  };
  for (const [name, chart] of Object.entries(charts)) {
    if (process.argv[5] && !process.argv[5].split(",").includes(name)) continue;
    await check(`C1/C9 ${name}: the file offers the field texts the same diagram written in the document offers`, async () => {
      const inline = await session(`\`\`\`{mermaid}\n${chart}\`\`\`\n`, {});
      const written = await offered(inline);
      await done(inline);
      const file = await session(`![D](${name})\n`, { [name]: chart });
      const kept = await offered(file);
      await done(file);
      assert.deepEqual(kept, written);
      return `both: ${JSON.stringify(kept)}`;
    });
  }
}

/** The middle of what `selector` draws in the first diagram (the way of diagramTextEditInChromium.test.ts). */
async function middleOf(t, selector) {
  await t.page.locator(".myst-diagram img").nth(0).evaluate((image) => image.scrollIntoView({ block: "center" }));
  await settle(t.page);
  return t.page.evaluate((wanted) => {
    const image = document.querySelectorAll(".myst-diagram img")[0];
    const source = decodeURIComponent(image.src.slice(image.src.indexOf(",") + 1));
    const root = new DOMParser().parseFromString(source, "image/svg+xml").documentElement;
    const svg = document.importNode(root, true);
    for (const styled of Array.from(svg.querySelectorAll("style, script"))) styled.remove();
    for (const styled of [svg, ...Array.from(svg.querySelectorAll("[style]"))]) styled.removeAttribute("style");
    svg.style.cssText = root.getAttribute("style") || "";
    const box = image.getBoundingClientRect();
    const host = document.body.appendChild(document.createElement("div"));
    host.style.setProperty("position", "fixed");
    host.style.setProperty("left", `${box.left}px`);
    host.style.setProperty("top", `${box.top}px`);
    svg.setAttribute("width", String(box.width));
    svg.setAttribute("height", String(box.height));
    host.attachShadow({ mode: "open" }).appendChild(svg);
    const node = svg.querySelector(wanted);
    const rect = node && node.getBoundingClientRect();
    host.remove();
    return rect && { x: rect.left + rect.width / 2, y: rect.top + rect.height / 2 };
  }, selector);
}

async function labels() {
  const cases = [
    ["sequence.mmd", "sequenceDiagram\n  participant A as Stored\n  participant B as Kept\n  A->>B: sends\n", "g.message > text", "sends"],
    ["class.mmd", "classDiagram\n  class A[\"Stored\"]\n  class B\n  A --> B : sends\n", "g.node", "Stored"],
    ["state.mmd", "stateDiagram-v2\n  state \"Stored\" as A\n  A --> B : sends\n", "g.edgeLabel", "sends"],
    ["er.mmd", "erDiagram\n  A[\"Stored\"] ||--o{ B : sends\n", "g.node", "Stored"],
    ["er.mmd", "erDiagram\n  A[\"Stored\"] ||--o{ B : sends\n", "g.edgeLabel", "sends"],
  ];
  for (const [name, chart, selector, label] of cases) {
    await check(`C1 ${name}: field on ${selector} ${JSON.stringify(label)}, Enter writes the file`, async () => {
      const t = await session(`![D](${name})\n`, { [name]: chart });
      const where = await middleOf(t, selector);
      assert.ok(where, `the drawing holds ${selector}`);
      await doubleClickAt(t, where);
      assert.equal(await fields(t), 1, "a field");
      assert.equal(await t.page.inputValue(INPUT), label);
      const result = await enter(t, "Renamed");
      assert.equal(result.answer.ok, true, JSON.stringify(result.answer));
      const after = t.read(name).toString();
      assert.equal(after, chart.replace(label, "Renamed"));
      await done(t);
      return `${JSON.stringify(changed(chart, after))}`;
    });
  }
}

async function hosts() {
  const documentText = "# T\n\n```{mermaid} flow.mmd\n```\n";
  const matrix = [
    ["VS Code, comments shown", {}, false, true],
    ["VS Code, comments hidden with the Comments button", {}, true, false],
    ["VS Code, preview.showComments off", { configuration: { showComments: false } }, false, false],
    ["a host that saves no file (web Studio, Copilot canvas: capabilities.save false)", { save: false }, false, false, "pick"],
  ];
  for (const [name, options, hide, field, keeps] of matrix) {
    await check(`C10 ${name}: ${field ? "field, file written" : keeps ? "no field, click picks the element as before" : "no field, click opens the file"}`, async () => {
      const t = await session(documentText, { "flow.mmd": CHART }, options);
      if (hide) {
        await t.page.dispatchEvent("[data-sphinx-preview-comments-toggle]", "click");
        await still(t);
      }
      const before = await links(t);
      await doubleClick(t, 0, BOX_A);
      assert.equal(await fields(t), field ? 1 : 0);
      if (field) {
        const result = await enter(t, "Host");
        assert.equal(result.answer.ok, true);
        assert.equal(t.read("flow.mmd").toString(), CHART.replace("A[Stored]", "A[Host]"));
      } else {
        if (keeps) assert.equal(await t.page.locator("button[data-okf-comment-create=\"element\"]").count(), 1, "element picked");
        else assert.ok((await links(t)) > before, "previewLink sent");
        assert.equal(t.read("flow.mmd").toString(), CHART);
      }
      const note = `diagramFileEdit=${t.context.diagramFileEdit} showComments=${t.context.showComments} previewLink=${await links(t)}`;
      await done(t);
      return note;
    });
  }
}

(async () => {
  fs.mkdirSync(flowRoot, { recursive: true });
  browser = await chromium.launch();
  try {
    for (const group of [forms, bytesAndThreads, shownTwice, refusals, types, parity, labels, hosts]) {
      if (process.argv[4] && !process.argv[4].split(",").includes(group.name)) continue;
      log(`== ${group.name}`);
      await check(`${group.name} ran`, group);
    }
  } finally {
    await browser.close();
  }
  log(`== ${failed} failed`);
  process.exitCode = failed ? 1 : 0;
})();
