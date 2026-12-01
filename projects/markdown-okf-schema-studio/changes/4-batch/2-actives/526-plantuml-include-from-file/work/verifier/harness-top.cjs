// CR-526 Verifier real-flow harness. Run from a built worktree (npm run compile && npm run bundle):
//   node --import ./scripts/register-myst-patches.mjs <this file> <worktree> <output folder> <scenario...>
// The real PreviewManager of the built worktree renders each document (through the bundled render worker),
// its page is loaded in headless Chromium with the built page bundles and a stand-in for the VS Code
// webview API, the page's messages reach the real dispatcher, and the host's answers reach the page.
// No function that exists only after the change is called: the same script runs at the base and the head.
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [worktree, outDir, ...scenarioNames] = process.argv.slice(2);
const requireWt = createRequire(path.join(worktree, "package.json"));
const built = (relative) => require(path.join(worktree, "out", relative));
const { chromium } = requireWt("playwright-core");
const { PreviewManager } = built("src/session/previewManager");
const { createNodeFileSystem } = built("src/node-services/nodeFileSystem");
const { nodeHostPaths } = built("src/node-services/paths");
const { nodeRenderQueues } = built("src/node-services/build/buildQueue");
const { nodeLinkedTargetWatcher } = built("src/node-services/linkedTargetWatch");
const { nodeSchemaFiles } = built("src/node-services/schemaFiles");
const { createWorkerRenderer } = built("src/node-services/renderWorker");
const { createMemoryDocumentStore } = built("src/host-memory/memoryDocumentStore");
const { fakeAssetResolver } = built("test/shared/fakeAssets");
const { THEMES } = built("test/visual/themes");

const outRoot = path.resolve(outDir);
const scrub = (text) => {
  let out = String(text);
  const labels = [[outRoot, "<out>"], [path.resolve(worktree), "<worktree>"], [os.homedir(), "<home>"]];
  for (const [dir, label] of labels) {
    for (const form of [dir.replace(/\\/g, "\\\\"), dir, dir.replace(/\\/g, "/"), pathToFileURL(dir).href]) {
      out = out.split(form).join(label);
    }
  }
  return out.split(os.userInfo().username).join("<user>");
};
const say = (line) => console.log(scrub(line));
let failures = 0;
let checks = 0;
const check = (name, ok, got) => {
  checks += 1;
  if (!ok) failures += 1;
  say(`  [${ok ? "ok " : "NOT"}] ${name} :: ${typeof got === "string" ? got : JSON.stringify(got)}`);
};
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const noEvent = () => ({ dispose: () => undefined });
const asyncNoop = (target) => new Proxy(target, { get: (t, k) => (k in t ? t[k] : () => Promise.resolve(undefined)) });

/** One workspace on disk, one manager, one panel; `options` choose trust, engine and processes. */
async function open(browser, name, files, documentName, options = {}) {
  const root = path.join(outRoot, name);
  const workspace = path.join(root, "workspace");
  fs.rmSync(root, { recursive: true, force: true });
  for (const [relative, text] of Object.entries(files)) {
    fs.mkdirSync(path.dirname(path.join(workspace, relative)), { recursive: true });
    fs.writeFileSync(path.join(workspace, relative), text);
  }
  const store = createMemoryDocumentStore();
  const idOf = (p) => pathToFileURL(p).toString();
  const documentOf = (relative) => {
    const file = path.join(workspace, relative);
    return store.get(idOf(file)) ?? store.add(idOf(file), files[relative], file);
  };
  const folder = { id: pathToFileURL(workspace).toString(), path: workspace, name: "workspace" };
  const trusted = options.trusted !== false;
  const log = [];
  const logger = new Proxy({}, { get: (_t, level) => (...args) => log.push([String(level), args.map((a) => a?.stack ?? String(a)).join(" ")]) });
  const renderer = createWorkerRenderer({ scriptPath: path.join(worktree, "out", "bundle", "renderWorker.js") });
  const head = { text: options.headText };
  const host = {
    files: createNodeFileSystem(),
    documents: { ...store, idOf },
    paths: nodeHostPaths,
    renderQueues: nodeRenderQueues,
    linkedTargets: nodeLinkedTargetWatcher,
    schemaFiles: nodeSchemaFiles,
    logger,
    previewRenderer: renderer,
    settings: { section: (section) => ({ get: (key, fallback) => (options.useJar && /plantuml$/iu.test(section) && key === "useJar" ? true : fallback) }) },
    capabilities: { processes: options.processes !== false, editorPairing: false },
    processes: asyncNoop({ run: () => Promise.reject(new Error("this probe starts no process")) }),
    workspace: {
      trusted, onDidGrantTrust: noEvent, folders: () => [folder], findFiles: async () => [],
      folderOf: (p) => (path.resolve(p).startsWith(workspace + path.sep) ? folder : undefined),
    },
    watcher: { watch: () => ({ onDidChange: noEvent, onDidCreate: noEvent, onDidDelete: noEvent, dispose: () => undefined }) },
    ui: asyncNoop({ setPreviewEditing: () => undefined }),
    vcs: {
      headText: async () => (head.text === undefined ? undefined : { text: head.text }),
      watchHead: () => undefined,
      userName: async () => undefined,
    },
    editors: asyncNoop({ visible: () => [], active: () => undefined }),
    theme: { kind: "light", onDidChange: noEvent },
    navigation: asyncNoop({}),
  };
  const manager = new PreviewManager(host, { lockNewPanelGroup: () => Promise.resolve(false), release: () => undefined });

  const listeners = [];
  const outbound = [];
  const inbound = [];
  const problems = [];
  let page;
  let html = "";
  let loading = Promise.resolve();
  let loads = 0;
  const theme = THEMES.find((t) => t.id === "light");
  const withPage = options.page !== false;
  if (withPage) {
    page = await browser.newPage({ viewport: { width: 760, height: 900 }, deviceScaleFactor: 1 });
    page.on("pageerror", (error) => problems.push(error.message));
    await page.exposeFunction("__toHost", (message) => {
      inbound.push(message);
      for (const listener of [...listeners]) listener(message);
    });
    await page.addInitScript(() => {
      let state = {};
      window.acquireVsCodeApi = () => ({ getState: () => state, setState: (next) => { state = next; }, postMessage: (m) => { void window.__toHost(m); } });
    });
  }
  const load = async (next) => {
    loads += 1;
    const file = path.join(root, `page-${loads}.html`);
    // VS Code hands the webview a string; the byte order mark keeps Chromium from guessing the encoding.
    fs.writeFileSync(file, "﻿" + next);
    await page.goto(pathToFileURL(file).href);
    await page.evaluate((variables) => {
      document.body.classList.add("vscode-light");
      for (const [key, value] of Object.entries(variables)) document.body.style.setProperty(key, value);
    }, theme.variables);
  };
  const panel = {
    visible: true, active: true, column: 1, title: "", cspSource: "file:",
    assets: fakeAssetResolver({ cspSource: "file:", url: (p) => pathToFileURL(p).href, extensionRoot: worktree }),
    bundleRoot: path.join(worktree, "out", "bundle"),
    get html() { return html; },
    set html(next) {
      if (next === html) return;
      html = next;
      if (withPage) loading = loading.then(() => load(next)).catch((error) => problems.push("load: " + error.message));
    },
    setResourceRoots: () => undefined,
    reveal: () => undefined,
    dispose: () => undefined,
    postMessage: (message) => {
      outbound.push(message);
      if (!withPage) return Promise.resolve(true);
      return loading.then(() => page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, message)).then(() => true, () => false);
    },
    onDidReceiveMessage: (listener) => {
      listeners.push(listener);
      return { dispose: () => { const i = listeners.indexOf(listener); if (i >= 0) listeners.splice(i, 1); } };
    },
    onDidChangeViewState: noEvent, onDidChangeLayout: noEvent, onDidDispose: noEvent,
  };
  const document = documentOf(documentName);
  const session = manager.createSession(panel, document, folder);
  const probe = {
    root, workspace, manager, session, page, panel, outbound, inbound, problems, log, store, documentOf, head, document,
    rel: (p) => (typeof p === "string" && p.startsWith(workspace) ? "<ws>/" + path.relative(workspace, p).replace(/\\/g, "/") : p),
    abs: (relative) => path.join(workspace, relative),
    /** Renders the document (or `target`) and waits for the page, with its diagrams outside diff cards drawn. */
    async render(target = document) {
      await manager.requestDocument(session, target);
      await probe.settle();
    },
    async settle() {
      await loading;
      if (!withPage) { await sleep(100); return; }
      await sleep(300);
      await page.waitForFunction(() => [...window.document.querySelectorAll(".myst-plantuml-diagram")]
        .filter((d) => !d.closest("[data-okf-sbs-side]")).every((d) => d.hasAttribute("data-render-state")), undefined, { timeout: 90_000, polling: 200 })
        .catch((error) => problems.push("wait: " + error.message.split("\n")[0]));
      await sleep(700);
    },
    async edit(target, text) {
      await store.applyEdits(target, [{ start: 0, end: target.getText().length, text }]);
    },
    figures: () => page.evaluate(() => [...window.document.querySelectorAll(".myst-plantuml-diagram")].map((d) => {
      const src = d.querySelector("img")?.getAttribute("src") || "";
      const svg = src ? decodeURIComponent(src.slice(src.indexOf(",") + 1)) : "";
      return {
        base: d.getAttribute("data-plantuml-base"),
        side: d.closest("[data-okf-sbs-side]")?.getAttribute("data-okf-sbs-side") ?? null,
        state: d.getAttribute("data-render-state"),
        message: d.querySelector("p")?.textContent ?? "",
        texts: svg ? [...new DOMParser().parseFromString(svg, "image/svg+xml").querySelectorAll("text")].map((t) => t.textContent) : [],
      };
    })),
    showFigures(figures) {
      for (const f of figures) {
        say(`    figure side=${f.side} base=${probe.rel(f.base)} state=${f.state} message=${JSON.stringify(f.message)} texts=${JSON.stringify(f.texts)}`);
      }
    },
    /** The include requests of the page (or of the probe) with the host's answers, from index `from`. */
    exchanges(from = 0) {
      return inbound.slice(from).filter((m) => m.type === "previewPlantUmlInclude").map((m) => {
        const answer = outbound.find((o) => o.type === "previewPlantUmlIncludeResult" && o.editId === m.editId);
        return { path: m.path, from: probe.rel(m.from), ok: answer?.ok, reason: answer?.reason, id: probe.rel(answer?.id) };
      });
    },
    /** Sends an include request to the real dispatcher, as a page message, and returns the answer. */
    async ask(pathAsked, from, documentId = session.documentUri) {
      probe.asks = (probe.asks ?? 0) + 1;
      const stage = session.stage;
      const message = {
        type: "previewPlantUmlInclude", documentId, revision: stage?.activeDocumentRevision ?? 1,
        requestId: stage?.requestId ?? 1, editId: `probe-${probe.asks}`, path: pathAsked, from,
      };
      const current = probe.live();
      current.manager.handlePageMessage(current.session, message);
      for (let turn = 0; turn < 200; turn += 1) {
        const answer = outbound.find((o) => o.type === "previewPlantUmlIncludeResult" && o.editId === message.editId);
        if (answer) return { ok: answer.ok, reason: answer.reason, id: probe.rel(answer.id), text: answer.text };
        await sleep(10);
      }
      return { ok: undefined, reason: "no answer (message dropped)" };
    },
    live: () => ({ manager, session }),
    async close() {
      const errors = log.filter(([level]) => level === "error");
      if (errors.length) say("  logger errors: " + JSON.stringify(errors).slice(0, 2000));
      if (problems.length) say("  page problems: " + JSON.stringify(problems));
      manager.disposeAll(false);
      renderer.dispose?.();
      if (page) await page.close();
      say(`  render worker: ${JSON.stringify(renderer.stats())}; full page loads: ${loads}`);
    },
    loads: () => loads,
    renderer,
  };
  return probe;
}

// ----- documents -----

const umlFileCase = {
  "docs/release-flow.md": "# Release flow\n\nThe diagram comes from a file that includes its participants.\n\n```{uml} diagrams/flow.puml\n```\n",
  "docs/diagrams/flow.puml": "@startuml\n!include participants.puml\nWriter -> Reviewer : send the draft\nReviewer -> Writer : approve\n@enduml\n",
  "docs/diagrams/participants.puml": "actor Writer\nparticipant Reviewer\n",
};
const includedCase = {
  "docs/handbook.md": "# Handbook\n\nThe review step is written in a chapter of its own.\n\n```{include} chapters/review.md\n```\n",
  "docs/chapters/review.md": "## Review step\n\n```plantuml\n@startuml\n!include roles.puml\nAuthor -> Editor : submit\nEditor -> Author : comment\n@enduml\n```\n",
  "docs/chapters/roles.puml": "actor Author\nparticipant Editor\n",
};

async function pageCase(browser, name, files, documentName, includeName, names, shot) {
  say(`== ${name}`);
  const p = await open(browser, name, files, documentName);
  try {
    await p.render();
    const figures = await p.figures();
    p.showFigures(figures);
    const exchanges = p.exchanges();
    say("    include exchanges: " + JSON.stringify(exchanges));
    check("one figure, drawn", figures.length === 1 && figures[0].state === "rendered", figures.map((f) => f.state));
    check("the picture holds the names the included file declares", names.every((n) => figures[0]?.texts.includes(n)), figures[0]?.texts);
    check("the include was asked from the base and served", exchanges.length >= 1 && exchanges.every((e) => e.ok === true && e.path === includeName && e.from !== null), exchanges);
    const clip = await p.page.evaluate(() => {
      const main = window.document.getElementById("sphinx-myst-preview-content");
      const bottoms = [...main.querySelectorAll("*")].map((e) => e.getBoundingClientRect().bottom);
      return { height: Math.ceil(Math.max(...bottoms) + window.scrollY) };
    });
    await p.page.setViewportSize({ width: 760, height: Math.min(Math.max(clip.height + 24, 360), 900) });
    await sleep(300);
    await p.page.screenshot({ path: path.join(outRoot, shot) });
    say("    screenshot: " + shot);
  } finally {
    await p.close();
  }
}

const scenarios = {

  // A top-level {include} removed since the last commit: other contents of the included document.
  async tops(browser) {
    const directive = "```{include} chapters/review.md\n```\n";
    const fence = "```plantuml\n@startuml\n!include roles.puml\nAuthor -> Editor : submit\n@enduml\n```\n";
    const umlFile = "```{uml} flow.puml\n```\n";
    const shapes = {
      "uml-file": { block: directive, inner: umlFile },
      "in-note": { block: directive, inner: ":::{note}\n" + fence + ":::\n" },
      "in-list": { block: directive, inner: "- Step:\n\n  ```plantuml\n  @startuml\n  !include roles.puml\n  Author -> Editor : submit\n  @enduml\n  ```\n" },
      "in-quote": { block: directive, inner: "> ```{uml} flow.puml\n> ```\n" },
      "in-dropdown": { block: directive, inner: "::::{dropdown} More\n" + fence + "::::\n" },
      "in-tabs": { block: directive, inner: "::::{tab-set}\n:::{tab-item} One\n" + fence + ":::\n::::\n" },
      "with-paragraph": { block: "An old sentence that goes too.\n\n" + directive, inner: fence },
      "replaced": { block: directive, inner: fence, instead: "A new sentence takes the place of the chapter.\n" },
    };
    const kept = "\n## Kept\n\n```plantuml\n@startuml\nBob -> Alice : hello\n@enduml\n```\n";
    const lead = "# Handbook\n\nThe review step is written in a chapter of its own.\n";
    for (const [shape, { block, inner, instead }] of Object.entries(shapes)) {
      say(`== top ${shape}`);
      const before = lead + "\n" + block + kept;
      const after = lead + (instead ? "\n" + instead : "") + kept;
      const files = {
        ...includedCase,
        "docs/handbook.md": before,
        "docs/chapters/review.md": "## Review step\n\n" + inner,
        "docs/chapters/flow.puml": "@startuml\n!include roles.puml\nAuthor -> Editor : submit\n@enduml\n",
      };
      const p = await open(browser, `t-${shape}`, files, "docs/handbook.md", { headText: before });
      try {
        // Control: with the include in place, the page holds the included diagram.
        await p.render();
        await sleep(1500);
        const control = await p.page.evaluate(() => window.document.querySelectorAll("#sphinx-myst-preview-content [data-sphinx-preview-included] .myst-plantuml-diagram, #sphinx-myst-preview-content .myst-plantuml-diagram[data-sphinx-preview-included]").length);
        await p.edit(p.document, after);
        await p.render();
        await p.page.evaluate(() => window.document.querySelector("[data-sphinx-preview-sbs-toggle]").click());
        await sleep(4000);
        const seen = await p.page.evaluate(() => ({
          cards: [...window.document.querySelectorAll("[data-okf-sbs-card]")].map((card) => ({
            kind: card.getAttribute("data-okf-sbs-card"),
            diagrams: card.querySelectorAll(".myst-plantuml-diagram").length,
            text: card.textContent.replace(/\s+/g, " ").trim().slice(0, 160),
          })),
        }));
        say(`    included diagrams before the removal: ${control}`);
        say("    cards: " + JSON.stringify(seen.cards));
        check(`top ${shape}: no diagram in the comparison`, control > 0 && seen.cards.every((card) => card.diagrams === 0), seen.cards);
      } finally {
        await p.close();
      }
    }
  },
  "ac1-uml": (browser) => pageCase(browser, "ac1-uml", umlFileCase, "docs/release-flow.md", "participants.puml", ["Writer", "Reviewer"], "uml-file.png"),
  "ac1-included": (browser) => pageCase(browser, "ac1-included", includedCase, "docs/handbook.md", "roles.puml", ["Author", "Editor"], "included-doc.png"),

  // An open preview gains a diagram, then loses it: content patches, and a base of an earlier render.
  async patch(browser) {
    say("== patch: a diagram added to an open preview arrives as a content patch");
    // A first diagram without an include keeps the page's scripts the same, so the edit can patch.
    const inline = "\n```plantuml\n@startuml\nBob -> Alice : hello\n@enduml\n```\n";
    const files = { ...umlFileCase, "docs/release-flow.md": "# Release flow\n" + inline };
    const p = await open(browser, "patch", files, "docs/release-flow.md");
    try {
      await p.render();
      const first = await p.figures();
      check("one figure without a base at first", first.length === 1 && first[0].base === null && first[0].state === "rendered", first.map((f) => f.state));
      const loadsBefore = p.loads();
      const mark = p.outbound.length;
      await p.edit(p.document, umlFileCase["docs/release-flow.md"] + inline);
      await p.render();
      const figures = await p.figures();
      p.showFigures(figures);
      const types = [...new Set(p.outbound.slice(mark).map((m) => m.type))];
      check("the update was a content patch, no reload", p.loads() === loadsBefore && types.includes("previewContentPatch"), { loadsBefore, loads: p.loads(), types });
      const added = figures.find((f) => f.base !== null);
      check("the new diagram is drawn with the included participants", figures.length === 2 && added?.state === "rendered" && added.texts.includes("Writer"), figures.map((f) => f.state));
      say("    include exchanges: " + JSON.stringify(p.exchanges()));
      const base = added?.base;
      await p.edit(p.document, "# Release flow\n\nThe diagram was removed again.\n");
      await p.render();
      check("no figure after the removal", (await p.figures()).length === 0, "none");
      const behind = await p.ask("participants.puml", base);
      check("a request from the base of an earlier applied render of this document is served (decision 4)", behind.ok === true, behind);
    } finally {
      await p.close();
    }
  },

  // What the host refuses: invented and raw-HTML bases, escapes, and a switch of document.
  async gate(browser) {
    say("== gate: refused requests, and the document switch");
    const secret = "participant Hidden\n";
    const files = {
      ...umlFileCase,
      "docs/diagrams/unused.puml": "@startuml\n!include participants.puml\n@enduml\n",
      "docs/private/notes.puml": "@startuml\n@enduml\n",
      "docs/private/names.puml": secret,
      "docs/release-flow.md": umlFileCase["docs/release-flow.md"]
        + "\n<div class=\"myst-plantuml-diagram\" data-plantuml-base=\"__RAW__\">@startuml\n!include names.puml\n@enduml</div>\n",
      "docs/second.md": "# Second\n\n```{uml} other/second.puml\n```\n",
      "docs/other/second.puml": "@startuml\n!include second-roles.puml\nOwner -> Guest : invite\n@enduml\n",
      "docs/other/second-roles.puml": "actor Owner\nactor Guest\n",
    };
    const rawBase = path.join(outRoot, "gate", "workspace", "docs", "private", "notes.puml");
    files["docs/release-flow.md"] = files["docs/release-flow.md"].replace("__RAW__", rawBase);
    fs.writeFileSync(path.join(outRoot, "outside-the-workspace.puml"), "participant Outside\n");
    const p = await open(browser, "gate", files, "docs/release-flow.md");
    try {
      await p.render();
      const figures = await p.figures();
      p.showFigures(figures);
      say("    include exchanges of the page: " + JSON.stringify(p.exchanges()));
      const aBase = p.abs("docs/diagrams/flow.puml");
      const raw = figures.find((f) => f.base === rawBase);
      say("    raw HTML element in the page keeps data-plantuml-base: " + Boolean(raw));
      check("control: the base the render wrote is served", (await p.ask("participants.puml", aBase)).ok === true, await p.ask("participants.puml", aBase));
      const invented = await p.ask("participants.puml", p.abs("docs/diagrams/unused.puml"));
      check("an invented from (a real file no render named) is refused", invented.ok === false && invented.reason === "PlantUML file participants.puml could not be read.", invented);
      const rawAnswer = await p.ask("names.puml", rawBase);
      check("the data-plantuml-base of raw HTML is no accepted from", rawAnswer.ok === false && !rawAnswer.text, rawAnswer);
      const outside = await p.ask("../../../outside-the-workspace.puml", aBase);
      check("from an accepted base, a file outside the workspace is refused", outside.ok === false && !outside.text, outside);
      const absolute = await p.ask(path.join(outRoot, "outside-the-workspace.puml"), aBase);
      check("from an accepted base, an absolute path outside the workspace is refused", absolute.ok === false && !absolute.text, absolute);

      const second = p.documentOf("docs/second.md");
      p.manager.switchAfterFlush(p.session, second);
      for (let turn = 0; turn < 500 && !(p.session.documentUri === second.id && p.session.stage?.activeDocumentIdentity === second.id); turn += 1) await sleep(20);
      await p.manager.rendering.pendingShow(p.session);
      await p.settle();
      const secondFigures = await p.figures();
      p.showFigures(secondFigures);
      check("after the switch the new document's diagram is drawn", secondFigures.length === 1 && secondFigures[0].state === "rendered", secondFigures.map((f) => f.state));
      const stale = await p.ask("participants.puml", aBase);
      check("after the switch a base of the previous document is refused", stale.ok === false, stale);
      const secondBase = p.abs("docs/other/second.puml");
      check("after the switch the new document's base is served", (await p.ask("second-roles.puml", secondBase)).ok === true, "second.puml");

      // Back to the first document: ask at once, before any render of it was applied.
      const first = p.document;
      p.manager.switchDocument(p.session, first);
      const early = p.ask("participants.puml", aBase, first.id);
      const earlyOld = p.ask("second-roles.puml", secondBase, first.id);
      const [e1, e2] = [await early, await earlyOld];
      check("back, before the render is applied, the dropped base is refused", e1.ok === false, e1);
      check("back, the base of the document left is refused", e2.ok === false, e2);
      for (let turn = 0; turn < 500 && p.session.stage?.activeDocumentIdentity !== first.id; turn += 1) await sleep(20);
      await p.manager.rendering.pendingShow(p.session);
      await p.settle();
      const again = await p.ask("participants.puml", aBase);
      check("after the new render the base is served again", again.ok === true, again);
    } finally {
      await p.close();
    }
  },

  // The host and default matrix of the evidence plan.
  async matrix(browser) {
    const files = { ...umlFileCase, "shared/common.puml": "participant Shared\n" };
    const rows = [
      ["builtin-trusted", {}, true],
      ["builtin-restricted", { trusted: false }, true],
      ["usejar-trusted", { useJar: true }, false],
      ["usejar-no-processes", { useJar: true, processes: false }, true],
    ];
    for (const [name, options, served] of rows) {
      say(`== matrix ${name} ${JSON.stringify(options)}`);
      const p = await open(browser, "matrix-" + name, files, "docs/release-flow.md", options);
      try {
        await p.render();
        const figures = await p.figures();
        p.showFigures(figures);
        say(`    engine=${p.manager.plantUml.engineFor(p.session)} restrictedReads=${p.session.restrictedReads} include exchanges: ${JSON.stringify(p.exchanges())}`);
        const base = p.abs("docs/diagrams/flow.puml");
        const own = await p.ask("participants.puml", base);
        const above = await p.ask("../../shared/common.puml", base);
        if (served) {
          check("the page draws the diagram", figures.length === 1 && figures[0].state === "rendered", figures.map((f) => f.state));
          check("the include next to the base is served", own.ok === true, own);
          if (options.trusted === false) check("a file above the document's folder is refused", above.ok === false && !above.text, above);
          else check("a file inside the workspace, above the document's folder, is served", above.ok === true, above);
        } else {
          const fromNull = await p.ask("diagrams/participants.puml", null);
          check("useJar on: no include is served from a base", own.ok === false && own.reason === "The built-in PlantUML engine is not in use.", own);
          check("useJar on: no include is served from the document", fromNull.ok === false && fromNull.reason === "The built-in PlantUML engine is not in use.", fromNull);
        }
      } finally {
        await p.close();
      }
    }
  },

  // More include bases in one render than the host keeps.
  async bound(browser) {
    say("== bound: 1030 distinct include bases in one render (no page; the host's gate only)");
    const files = { "docs/d/inc.puml": "participant Bound\n" };
    const blocks = [];
    for (let i = 1; i <= 1030; i += 1) {
      const name = `d/f${String(i).padStart(4, "0")}.puml`;
      files["docs/" + name] = "@startuml\n!include inc.puml\n@enduml\n";
      blocks.push("```{uml} " + name + "\n```\n");
    }
    files["docs/many.md"] = "# Many\n\n" + blocks.join("\n");
    const p = await open(browser, "bound", files, "docs/many.md", { page: false });
    try {
      await p.render();
      for (let turn = 0; turn < 600 && !p.session.stage; turn += 1) await sleep(50);
      await p.manager.rendering.pendingShow(p.session);
      say("    bases of the render the host holds: " + (p.session.stage?.plantUmlBases?.length ?? "no such field"));
      const base = (i) => p.abs(`docs/d/f${String(i).padStart(4, "0")}.puml`);
      const six = await p.ask("inc.puml", base(6));
      const seven = await p.ask("inc.puml", base(7));
      const last = await p.ask("inc.puml", base(1030));
      check("base 6 of 1030 is refused (only the last 1024 are kept)", six.ok === false, six);
      check("base 7 of 1030 is served", seven.ok === true, seven);
      check("base 1030 is served", last.ok === true, last);
      await p.edit(p.document, files["docs/many.md"] + "\nOne more line.\n");
      const before = p.session.stage?.requestId;
      await p.manager.requestDocument(p.session, p.document);
      say(`    re-render applied: request ${before} -> ${p.session.stage?.requestId}`);
      const sevenAgain = await p.ask("inc.puml", base(7));
      check("after the render is applied again, base 7 is accepted again", sevenAgain.ok === true, sevenAgain);
    } finally {
      await p.close();
    }
  },

  // The side-by-side comparison with the last commit, whose text still has the {include}.
  async sbs(browser) {
    const cases = [
      { key: "include", what: "{include}", files: includedCase, doc: "docs/handbook.md", after: "# Handbook\n\nThe review step is written in a chapter of its own.\n", from: "docs/chapters/review.md", asked: "roles.puml" },
      { key: "uml", what: "{uml}", files: umlFileCase, doc: "docs/release-flow.md", after: "# Release flow\n\nThe diagram comes from a file that includes its participants.\n", from: "docs/diagrams/flow.puml", asked: "participants.puml" },
    ];
    const kept = "\n## Kept\n\n```plantuml\n@startuml\nBob -> Alice : hello\n@enduml\n```\n";
    for (const c of cases) for (const seen of [false, true]) {
      const before = c.files[c.doc] + kept;
      const after = c.after + kept;
      say(`== sbs: ${seen ? `the preview was open before the ${c.what} was removed` : `the preview opened after the ${c.what} was removed`}`);
      const files = { ...c.files, [c.doc]: seen ? before : after };
      const p = await open(browser, `sbs-${c.key}-${seen ? "seen" : "unseen"}`, files, c.doc, { headText: before });
      try {
        await p.render();
        if (seen) {
          p.showFigures(await p.figures());
          await p.edit(p.document, after);
          await p.render();
        }
        say("    figures before the comparison: " + (await p.figures()).length + "; engine script on the page: " + await p.page.evaluate(() => [...window.document.scripts].some((x) => x.src.endsWith("plantumlPreview.js"))));
        const mark = p.inbound.length;
        await p.page.evaluate(() => window.document.querySelector("[data-sphinx-preview-sbs-toggle]").click());
        await p.page.waitForFunction(() => window.document.querySelector("[data-okf-sbs-card]"), undefined, { timeout: 30_000 })
          .catch((error) => say("    no card: " + error.message.split("\n")[0]));
        await sleep(3000);
        say("    cards: " + JSON.stringify(await p.page.evaluate(() => [...window.document.querySelectorAll("[data-okf-sbs-card]")].map((card) => ({
          kind: card.getAttribute("data-okf-sbs-card"),
          lastCommit: card.querySelector("[data-okf-sbs-side='base']")?.textContent.replace(/\s+/g, " ").trim().slice(0, 90),
          diagramsOfLastCommit: card.querySelectorAll("[data-okf-sbs-side='base'] .myst-plantuml-diagram").length,
        })))));
        const sent = p.outbound.filter((m) => m.type === "previewBaselineDiff").pop();
        say("    last-commit text the host sent: " + JSON.stringify(sent && await p.page.evaluate(({ html, hunks }) => {
          const template = window.document.createElement("template");
          template.innerHTML = html;
          return { hunks, diagrams: [...template.content.querySelectorAll(".myst-plantuml-diagram")].map((d) => ({
            hasBase: d.hasAttribute("data-plantuml-base"), inIncludedContent: Boolean(d.closest("[data-sphinx-preview-included]")) })) };
        }, { html: sent.html, hunks: sent.hunks }), (key, value) => value));
        say("    right after the comparison is shown:");
        p.showFigures(await p.figures());
        say("    include exchanges so far: " + JSON.stringify(p.exchanges(mark)));
        // A theme switch draws every diagram of the page again, the cards' too.
        await p.page.evaluate(() => {
          window.document.body.classList.replace("vscode-light", "vscode-dark");
          window.document.body.style.setProperty("--vscode-editor-background", "#1f1f1f");
          window.document.body.style.backgroundColor = "#1f1f1f";
        });
        await p.page.waitForFunction(() => [...window.document.querySelectorAll(".myst-plantuml-diagram")].every((d) => d.hasAttribute("data-render-state")), undefined, { timeout: 60_000 })
          .catch((error) => say("    cards not drawn after a theme switch: " + error.message.split("\n")[0]));
        await sleep(2000);
        say("    after a theme switch:");
        const figures = await p.figures();
        p.showFigures(figures);
        say("    include exchanges: " + JSON.stringify(p.exchanges(mark)));
        const base = p.abs(c.from);
        const direct = await p.ask(c.asked, base);
        say("    a request from the old text's including file: " + JSON.stringify(direct));
      } finally {
        await p.close();
      }
    }
  },
};

(async () => {
  fs.mkdirSync(outRoot, { recursive: true });
  const browser = await chromium.launch({ args: ["--allow-file-access-from-files"] });
  try {
    for (const name of scenarioNames) {
      if (!scenarios[name]) throw new Error("unknown scenario " + name);
      await scenarios[name](browser);
    }
  } finally {
    await browser.close();
  }
  say(`== ${scenarioNames.join(" ")}: checks=${checks} not-ok=${failures}`);
  process.exit(0);
})().catch((error) => { console.error(scrub(error.stack ?? error)); process.exit(1); });
