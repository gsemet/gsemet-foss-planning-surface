// CR-543 restyle probe. Plays the real flow of one comment save in Chromium and counts restyled elements.
// Usage: node probe.cjs <root with src/ and compiled out/> <comma list of scenarios> [comma list of variants] [--steps] [--why]
// Reads the project only; writes nothing in it (page files go under PROBE_TMP).
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

// playwright-core and esbuild come from the node_modules of the folder the probe runs in
const WT = process.cwd();
const ROOT = path.resolve(process.argv[2]);
const SCENARIOS = process.argv[3].split(",");
const VARIANTS = (process.argv[4] && !process.argv[4].startsWith("--") ? process.argv[4] : "none").split(",");
const STEPS = process.argv.includes("--steps");
const WHY = process.argv.includes("--why");
const TMP = process.env.PROBE_TMP;
if (!TMP) throw new Error("PROBE_TMP is required");

const req = createRequire(WT + "/package.json");
const { chromium } = req("playwright-core");
const esbuild = req("esbuild");
const out = (p) => require(path.join(ROOT, "out", p));
const tryOut = (p) => { try { return out(p); } catch { return undefined; } };

const { reanchorThreads } = out("src/core/comments/anchoring");
const { renderPreviewDocument } = out("src/core/render/renderPipeline");
const { createNodeFileSystem } = out("src/node-services/nodeFileSystem");
const { buildPreviewWebviewHtml } = out("src/session/webview");
const { planContentPatch } = out("src/core/preview/contentPatch");
const { PERF547_FILE, PERF547_SHAPE, perf547Document } = out("test/probe/perf547Document");
const { fakeAssetResolver } = out("test/shared/fakeAssets");
const { highlightLanguageNames } = out("src/core/render/highlight");
const placement = tryOut("src/core/comments/inFilePlacement");
const documentComments = tryOut("src/session/features/documentComments");
const textEdit = tryOut("src/core/edits/textEdit");

// ---- source variants and step marks, applied in memory while bundling ----------------------------
const must = (source, from, to, file) => {
  if (!source.includes(from)) throw new Error(`anchor not found in ${file}: ${from}`);
  return source.replace(from, () => to);
};
const step = (name) => `;(window as any).__step?.("${name}");`;
const after = (source, line, name, file) => must(source, line, line + step(name), file);

const MARKS = {
  "contentPatch.ts": (s, f) => {
    s = after(s, "const restoreRadioFocus = parts.checkboxes.keepRadioFocus();", "collect state", f);
    s = after(s, "parts.motion.hold();", "motion.hold", f);
    s = after(s, "rt.selection.clearBlockSelection(true);", "close editors/overlays", f);
    s = after(s, "parts.contentMorph.replace(main, message.contentHtml);", "contentMorph.replace", f);
    s = after(s, "syncAlignedFloat(main);", "syncAlignedFloat", f);
    s = after(s, "parts.codeCopy.refresh();", "codeCopy.refresh", f);
    s = after(s, "document.documentElement.setAttribute(\"data-sphinx-preview-request-id\", String(context.requestId));", "html identity attributes", f);
    s = after(s, "parts.statusRegion.applyStatusRegion(message);", "statusRegion", f);
    for (const [line, name] of [
      ["rt.editMode.applyEditMode(state.editMode);", "applyEditMode"],
      ["parts.warningBanner.update();", "warningBanner"],
      ["parts.stickyBand.updateStickyHeadings();", "stickyHeadings"],
      ["rt.input.applyFrontmatterVisibility();", "visibility"],
      ["applyFigureSizes(document);", "figureSizes"],
      ["applySpanColors(document, isSafeOkfColor);", "spanColors"],
      ["rt.scroll.markWideTables();", "markWideTables"],
      ["parts.widthMode.update();", "widthMode"],
      ["parts.firstClearance.update();", "firstClearance"],
      ["parts.headingFold.apply();", "headingFold"],
      ["rt.blankLines.refresh();", "blankLines"],
      ["parts.find.refresh();", "find"],
      ["parts.tocColumn.refresh();", "tocColumn"],
      ["parts.chipToggle.apply();", "chipToggle"],
      ["parts.tabs.apply();", "tabs"],
      ["parts.inlineThreads.apply();", "inlineThreads"],
      ["parts.incomingChanges.apply();", "incomingChanges"],
      ["parts.sideBySide.apply();", "sideBySide"],
      ["parts.commentThreads.apply();", "commentThreads.apply"],
      ["rt.scroll.measure();", "scroll.measure"],
    ]) s = after(s, line, name, f);
    s = after(s, "initializeContent({ restore: true });", "restoreState", f);
    s = after(s, "parts.linkNavigation.rescan();\n    rt.bus.emit(\"contentReplaced\", undefined);", "rescan + contentReplaced", f);
    s = after(s, "parts.motion.glow(message.updatedRanges);", "ready + selection + glow", f);
    return s;
  },
  "contentMorph.ts": (s, f) => {
    s = after(s, "template.innerHTML = html;", "morph: parse", f);
    s = must(s, "container.replaceChildren(...nodes);", `${step("morph: plan + copyPositions")}\n      container.replaceChildren(...nodes);${step("morph: swap children")}`, f);
    return s;
  },
  "commentThreads.ts": (s, f) => {
    s = after(s, "if (afresh) placements.update([]);", "threads: remove all", f);
    s = after(s, "const moved = placements.update(threads);", "threads: place all", f);
    return s;
  },
};

const IN_PLACE = `const keepSet = new Set(nodes);
      for (const old of Array.from(container.childNodes)) if (!keepSet.has(old)) container.removeChild(old);
      let ref: ChildNode | null = container.firstChild;
      for (const node of nodes) {
        if (node === ref) ref = ref.nextSibling;
        else container.insertBefore(node, ref);
      }`;
const VARIANT_TRANSFORMS = {
  none: {},
  inplace: { "contentMorph.ts": (s, f) => must(s, "container.replaceChildren(...nodes);", IN_PLACE, f) },
};

const extraTransforms = process.env.PROBE_VARIANTS_FILE ? require(path.resolve(process.env.PROBE_VARIANTS_FILE))(must) : {};
Object.assign(VARIANT_TRANSFORMS, extraTransforms.transforms ?? {});
const CSS_VARIANTS = extraTransforms.css ?? {};

function pageBundle() {
  return (async () => {
    const { pageBundleOptions } = await import(pathToFileURL(path.join(ROOT, "scripts", "page-bundle.mjs")).href);
    const options = pageBundleOptions({ highlightLanguages: highlightLanguageNames(), minify: false });
    const plugin = {
      name: "probe",
      setup(build) {
        build.onLoad({ filter: /src[\\/]page[\\/].*\.ts$/ }, (args) => {
          const name = path.basename(args.path);
          let source = fs.readFileSync(args.path, "utf8").replace(/\r\n/g, "\n");
          let changed = false;
          // step marks first: their anchors are lines a variant may rewrite
          if (STEPS && MARKS[name]) { source = MARKS[name](source, name); changed = true; }
          for (const variant of VARIANTS) {
            const t = VARIANT_TRANSFORMS[variant];
            if (!t) { if (!CSS_VARIANTS[variant]) throw new Error("unknown variant " + variant); continue; }
            if (t[name]) { source = t[name](source, name); changed = true; }
          }
          return changed ? { contents: source, loader: "ts" } : undefined;
        });
      },
    };
    const result = await esbuild.build({ ...options, absWorkingDir: ROOT, write: false, logLevel: "silent", plugins: [...(options.plugins ?? []), plugin] });
    return result.outputFiles[0].text;
  })();
}

const VIEWPORT = { width: 670, height: 800 };
const NEW_THREAD = "t_0000000f";
const TIMEOUT = 30000;

async function main() {
  const root = fs.mkdtempSync(path.join(TMP, "page-"));
  const workspace = path.join(root, "workspace");
  const files = perf547Document();
  for (const [relative, content] of Object.entries(files)) {
    fs.mkdirSync(path.dirname(path.join(workspace, relative)), { recursive: true });
    fs.writeFileSync(path.join(workspace, relative), content);
  }
  const documentPath = path.join(workspace, PERF547_FILE);
  const markdown = files[PERF547_FILE];
  fs.mkdirSync(path.join(root, "out", "bundle"), { recursive: true });
  fs.writeFileSync(path.join(root, "out", "bundle", "preview.js"), await pageBundle());
  const assets = fakeAssetResolver({ cspSource: "file:", url: (p) => pathToFileURL(p).href, extensionRoot: root });
  const bundle = { ...assets, bundleUri: (...segments) => (segments[0] === "preview.js" ? assets.bundleUri(...segments) : undefined) };
  const documentId = pathToFileURL(documentPath).toString();
  const build = async (text, revision) => {
    const started = performance.now();
    const rendered = await renderPreviewDocument({
      files: createNodeFileSystem(),
      document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: revision, getText: () => text },
      workspaceRoot: workspace, requestId: revision, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin",
    });
    const built = await buildPreviewWebviewHtml(createNodeFileSystem(), rendered.html, workspace, bundle, {
      activeSourceFile: documentPath, documentId, revision, requestId: revision, previewThemeMode: "current", commentsEnabled: true,
      initialViewPreferences: { zoom: 100, widthMode: "auto", toc: false, incomingChanges: true, comments: true, toolbarCollapsed: true },
    }, workspace, undefined, VIEWPORT.width, true, [], "builtin");
    return { html: built.html, ms: performance.now() - started };
  };
  const first = await build(markdown, 1);
  let pageHtml = first.html;
  for (const variant of VARIANTS) if (CSS_VARIANTS[variant]) pageHtml = CSS_VARIANTS[variant](pageHtml, must);
  const pagePath = path.join(root, "page.html");
  fs.writeFileSync(pagePath, pageHtml);
  const sidecar = JSON.parse(files[PERF547_FILE.replace(/\.md$/u, ".comments.json")]).threads;
  const jsonThreads = (text) => reanchorThreads(text, sidecar).threads.map((t) => ({ ...t, orphaned: false, ...(placement ? { source: "json" } : {}) }));

  const browser = await chromium.launch();
  try {
    for (const scenario of SCENARIOS) await run(browser, scenario, { pagePath, root, documentId, markdown, build, first, jsonThreads });
  } finally {
    await browser.close();
    fs.rmSync(root, { recursive: true, force: true, maxRetries: 5 });
  }
}

const atRest = (page) => page.evaluate(() => new Promise((resolve) => {
  let still = 0;
  const observer = new MutationObserver(() => { still = 0; });
  observer.observe(document.documentElement, { subtree: true, childList: true, characterData: true, attributes: true });
  const frame = () => {
    if (document.getAnimations().some((a) => a.playState === "running")) still = 0;
    still += 1;
    if (still <= 10) { requestAnimationFrame(frame); return; }
    observer.disconnect();
    resolve();
  };
  requestAnimationFrame(frame);
}));

async function selectWords(page) {
  await page.evaluate(() => {
    const paragraph = [...document.querySelectorAll("#sphinx-myst-preview-content p")]
      .filter((c) => !c.closest("table, blockquote, li, [data-okf-properties]") && (c.textContent ?? "").length > 200)[1];
    const text = [...paragraph.childNodes].filter((n) => n.nodeType === 3 && n.textContent.trim() !== "").pop();
    paragraph.scrollIntoView({ block: "center", behavior: "instant" });
    const range = document.createRange();
    range.setStart(text, 10);
    range.setEnd(text, 29);
    window.getSelection().removeAllRanges();
    window.getSelection().addRange(range);
  });
}

async function run(browser, scenario, env) {
  const { pagePath, documentId, markdown, build, jsonThreads } = env;
  const page = await browser.newPage({ viewport: VIEWPORT, deviceScaleFactor: 1 });
  const errors = [];
  page.on("pageerror", (e) => errors.push(String(e)));
  await page.addInitScript((steps) => {
    const posted = [];
    Object.assign(window, { __posted: posted, acquireVsCodeApi: () => ({ getState: () => ({ viewToolbarHintShown: true }), setState: () => undefined, postMessage: (m) => { posted.push(m); } }) });
    let n = 0;
    window.__stepOn = false;
    if (steps) window.__step = (name) => {
      if (!window.__stepOn) return;
      void document.documentElement.offsetHeight;
      performance.mark(`step:${String(n++).padStart(3, "0")}:${name}`);
    };
  }, STEPS);
  await page.goto(pathToFileURL(pagePath).href);
  await page.waitForFunction(() => document.documentElement.getAttribute("data-sphinx-preview-width") === "auto", undefined, { timeout: TIMEOUT });
  await page.waitForFunction(() => [...document.images].every((i) => i.complete), undefined, { timeout: TIMEOUT });
  let shown = { revision: 1, requestId: 1, html: env.first.html, text: markdown };
  const send = (message) => page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); },
    { documentId, revision: shown.revision, requestId: shown.requestId, ...message });
  const threads0 = jsonThreads(markdown);
  if (scenario !== "edit-word-nothreads") {
    await send({ type: "previewComments", threads: threads0 });
    await page.waitForFunction((w) => document.querySelectorAll("mark[data-okf-comment-thread]").length >= w, PERF547_SHAPE.threads, { timeout: TIMEOUT });
  }
  if (process.env.PROBE_EDIT) {
    await page.evaluate(() => document.querySelector("[data-sphinx-preview-edit-toggle]").click());
    await page.waitForFunction(() => document.documentElement.getAttribute("data-sphinx-preview-edit-mode") === "on", undefined, { timeout: TIMEOUT });
  }
  await atRest(page);

  const isSave = scenario.startsWith("save") || scenario === "shipped";
  let newText;
  let newThreads;
  let selectionMessage;
  if (isSave) {
    await selectWords(page);
    await page.click("[data-okf-comment-create]", { timeout: TIMEOUT });
    await page.fill("[data-okf-comment-compose-input]", "Lorem ipsum review comment.");
    await atRest(page);
  }

  // The messages of the host for the edited text.
  const prepare = async (text, threads) => {
    const next = await build(text, shown.revision + 1);
    const plan = planContentPatch(shown.html, next.html);
    if (!plan) throw new Error("no content patch planned");
    return { text, threads, html: next.html, contentHtml: plan.contentHtml, renderMs: next.ms };
  };
  const patch = async (prepared) => {
    const nextRevision = shown.revision + 1;
    await send({ type: "previewContentPatch", next: { revision: nextRevision, requestId: nextRevision }, contentHtml: prepared.contentHtml,
      status: "success", label: "Up to date", diagnostics: [] });
    shown = { revision: nextRevision, requestId: nextRevision, html: prepared.html, text: prepared.text };
    lastContentHtml = prepared.contentHtml;
  };

  const info = {};
  let lastContentHtml;
  if (process.env.PROBE_DOM && process.env.PROBE_EDIT) {
    const handles = await page.evaluate(() => { const t = [...document.querySelectorAll("#sphinx-myst-preview-content table")]; const w = t[0].parentElement; const had = t[0].getAttribute("data-okf-row-shift"); t[0].removeAttribute("data-okf-row-shift"); const un = `unshifted left ${Math.round(t[0].getBoundingClientRect().left)} wrapper ${w.tagName}.${w.className} left ${Math.round(w.getBoundingClientRect().left)} width ${Math.round(w.getBoundingClientRect().width)} wstyle [${w.getAttribute("style")}] tstyle [${t[0].getAttribute("style")}]`; if (had) t[0].setAttribute("data-okf-row-shift", had); return `${un}; tables ${t.length} rowShift ${t.filter((x) => x.hasAttribute("data-okf-row-shift")).length} left<32 ${t.filter((x) => x.getBoundingClientRect().left < 32).length} lefts ${[...new Set(t.map((x) => Math.round(x.getBoundingClientRect().left)))]} widths ${[...new Set(t.map((x) => Math.round(x.getBoundingClientRect().width)))]}`; });
    info.beforeAction = handles;
  }
  await browser.startTracing(page, { categories: ["devtools.timeline", "disabled-by-default-devtools.timeline", "blink.user_timing",
    ...(WHY ? ["disabled-by-default-devtools.timeline.invalidationTracking", "disabled-by-default-devtools.timeline.stack"] : [])] });
  let trace;
  try {
    await page.evaluate(() => { window.__stepOn = true; performance.mark("restyle:start"); });
    const mark = (name) => page.evaluate((n) => { if (window.__step) window.__step(n); else performance.mark(`step:zz:${n}`); }, name);
    if (isSave) {
      await page.click("[data-okf-comment-compose-save]");
      const posted = await page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"), undefined, { timeout: TIMEOUT });
      selectionMessage = await posted.jsonValue();
      await mark("click Save (box sends)");
      const createdAt = "2026-11-26T10:00:00.000Z";
      if (scenario === "shipped" || !placement) {
        const { start, end } = selectionMessage.selection;
        const quote = "";
        await send({ type: "previewCommentResult", ok: true, kind: "create", threadId: NEW_THREAD });
        await mark("result (box closes)");
        const anchor = { line: start.line, endLine: end.endLine, quote: await page.evaluate(() => window.getSelection().toString()) || quote, prefix: "", suffix: "" };
        await send({ type: "previewComments", threads: [...threads0, { id: NEW_THREAD, anchor, resolved: false, createdAt, orphaned: false,
          comments: [{ id: "c_0000000f", author: "Ada", createdAt, body: selectionMessage.body }] }] });
        await mark("thread post");
      } else {
        const planned = await placement.planNewThread(markdown, selectionMessage.selection, { id: NEW_THREAD, resolved: false,
          comments: [{ id: "c_0000000f", author: "Ada", createdAt, body: selectionMessage.body }] });
        if (planned.refused) throw new Error(planned.refused);
        newText = textEdit.applyTextEdits(markdown, planned.edits);
        const own = await documentComments.postedDocumentThreads(newText);
        newThreads = [...own, ...jsonThreads(newText)];
        const prepared = await prepare(newText, newThreads);
        info.renderMs = Math.round(prepared.renderMs);
        info.newLines = newText.split("\n").length - markdown.split("\n").length;
        await send({ type: "previewCommentResult", ok: true, kind: "create", threadId: NEW_THREAD });
        await mark("result (box closes)");
        if (scenario === "save-post-first") {
          // The 150 ms post, still addressed to the render the page shows.
          await send({ type: "previewComments", threads: newThreads });
          await atRest(page);
          info.afterEarlyPost = await page.evaluate((id) => ({
            mark: document.querySelectorAll(`mark[data-okf-comment-thread="${id}"]`).length,
            badge: document.querySelectorAll(`button[data-okf-comment-badge="${id}"], [data-okf-comment-badge="${id}"]`).length,
            orphan: document.querySelectorAll(`[data-okf-orphan="${id}"], [data-okf-comment-orphan="${id}"]`).length,
          }), NEW_THREAD);
          await mark("early thread post (old content)");
          await patch(prepared);
          await mark("content patch (rest)");
        } else if (scenario === "save-patch-first") {
          await patch(prepared);
          await mark("content patch (rest)");
          await atRest(page);
          await mark("settle after patch");
          await send({ type: "previewComments", threads: newThreads });
          await mark("thread post");
        } else if (scenario === "save-patch-only") {
          await patch(prepared);
          await mark("content patch (rest)");
        } else throw new Error("unknown scenario " + scenario);
      }
    } else {
      let text = markdown;
      if (scenario.startsWith("edit-word")) {
        const at = markdown.indexOf(" closes this part", markdown.indexOf("marker3alpha"));
        text = markdown.slice(0, at) + " finishes this part" + markdown.slice(at + " closes this part".length);
      } else if (scenario === "edit-addline") {
        const at = markdown.indexOf("## Section 2 ");
        text = markdown.slice(0, at) + "One more paragraph.\n\n" + markdown.slice(at);
      } else if (scenario !== "identical") throw new Error("unknown scenario " + scenario);
      const prepared = await prepare(text, undefined);
      info.renderMs = Math.round(prepared.renderMs);
      await patch(prepared);
      await mark("content patch (rest)");
    }
    await atRest(page);
    await mark("settle");
    await page.evaluate(() => { performance.mark("restyle:end"); });
  } finally {
    trace = await browser.stopTracing();
  }
  const events = JSON.parse(trace.toString("utf8")).traceEvents;
  const start = events.find((e) => e.name === "restyle:start");
  const end = events.find((e) => e.name === "restyle:end");
  const mine = events.filter((e) => e.pid === start.pid && e.tid === start.tid && e.ts >= start.ts && e.ts <= end.ts).sort((a, b) => a.ts - b.ts);
  const count = (e) => e.args?.elementCount ?? e.args?.endData?.elementCount;
  const passes = mine.filter((e) => e.name === "UpdateLayoutTree" && count(e) !== undefined);
  const total = passes.reduce((s, e) => s + count(e), 0);
  const calls = await page.evaluate(() => window.__calls);
  if (calls) info.calls = calls;
  // A kept block must carry the line numbers of the new render: compare them after the patch.
  if (lastContentHtml !== undefined) info.staleLineAttributes = await page.evaluate((html) => {
    const names = ["data-line", "data-end-line", "data-okf-marker-line", "data-okf-marker-end-line", "data-okf-line", "data-okf-end-line", "data-okf-label-line",
      "data-okf-definition-line", "data-okf-footnote-line", "data-myst-checkbox-line", "data-myst-radio-line", "data-sphinx-source-line", "data-sphinx-source-end-line"];
    const values = (root) => {
      const seen = new Map();
      for (const element of root.querySelectorAll("*")) for (const name of names) {
        const value = element.getAttribute(name);
        if (value !== null) seen.set(`${element.tagName} ${name}=${value}`, (seen.get(`${element.tagName} ${name}=${value}`) ?? 0) + 1);
      }
      return seen;
    };
    const template = document.createElement("template");
    template.innerHTML = html;
    const want = values(template.content);
    const got = values(document.getElementById("sphinx-myst-preview-content"));
    let missing = 0;
    for (const [key, n] of want) missing += Math.max(0, n - (got.get(key) ?? 0));
    return missing;
  }, lastContentHtml);
  // PROBE_DOM=<folder>: the final content as one line per node (attributes sorted), to compare variants.
  if (process.env.PROBE_DOM) {
    const dom = await page.evaluate(() => {
      const main = document.getElementById("sphinx-myst-preview-content");
      main.normalize();
      const out = [];
      const walk = (node, depth) => {
        if (node.nodeType === 3) { if (node.textContent.trim() !== "") out.push(`${depth} #text ${node.textContent.trim().slice(0, 80)}`); return; }
        if (node.nodeType !== 1) return;
        out.push(`${depth} ${node.tagName} ${[...node.attributes].map((a) => `${a.name}=${a.value.replace(/page-[A-Za-z0-9]+/g, "page-X").slice(0, 120)}`).sort().join(" | ")}`);
        for (const child of node.childNodes) walk(child, depth + 1);
      };
      walk(main, 0);
      if (main.nextElementSibling) walk(main.nextElementSibling, 0);
      return out.join(String.fromCharCode(10));
    });
    fs.writeFileSync(path.join(process.env.PROBE_DOM, `${scenario}${process.env.PROBE_EDIT ? "-edit" : ""}.${VARIANTS.join("+")}.txt`), dom);
  }
  info.elements = await page.evaluate(() => document.getElementsByTagName("*").length);
  info.marks = await page.evaluate(() => document.querySelectorAll("mark[data-okf-comment-thread]").length);
  if (process.env.PROBE_EDIT) info.rowShift = await page.evaluate(() => document.querySelectorAll("table[data-okf-row-shift]").length);
  if (errors.length) info.errors = errors;
  console.log(`\n=== ${path.basename(ROOT)} | ${scenario} | ${VARIANTS.join("+")}${STEPS ? " | steps(flushed)" : ""} => total ${total} in ${passes.length} passes; largest ${Math.max(0, ...passes.map(count))}`);
  console.log("passes: " + passes.map(count).join(", "));
  console.log(JSON.stringify(info));
  if (STEPS || scenario.startsWith("save")) {
    // Passes are attributed to the first step mark that follows them.
    const marks = mine.filter((e) => /^step:/.test(e.name));
    const seen = new Set();
    let previous = start.ts;
    for (const m of [...marks, { name: "step:end:after last mark", ts: end.ts }]) {
      if (seen.has(m.name + m.ts)) continue;
      seen.add(m.name + m.ts);
      const inside = passes.filter((p) => p.ts >= previous && p.ts < m.ts);
      const sum = inside.reduce((s, e) => s + count(e), 0);
      if (sum > 0) console.log(`  ${String(sum).padStart(6)}  ${m.name.split(":").slice(2).join(":")}  [${inside.map(count).join(",")}]`);
      previous = m.ts;
    }
  }
  if (WHY) {
    // For each large pass, the invalidations recorded since the pass before it.
    let previous = start.ts;
    for (const p of passes) {
      if (count(p) >= Number(process.env.PROBE_WHY_MIN ?? 300)) {
        const tally = new Map();
        for (const e of mine) {
          if (e.ts < previous || e.ts > p.ts + (p.dur ?? 0) || !/InvalidationTracking|InvalidatorInvalidationTracking/.test(e.name) || /Layout/.test(e.name)) continue;
          const d = e.args?.data ?? {};
          const stack = (d.stackTrace ?? []).slice(0, 3).map((f) => f.functionName).filter(Boolean).join("<");
          const key = [e.name.replace("InvalidationTracking", ""), d.reason, d.extraData, d.invalidationList ? JSON.stringify(d.invalidationList).slice(0, 160) : undefined,
            d.changedAttribute, d.changedClass, d.changedPseudo, d.selectorPart,
            /^(HTML|BODY|MAIN)/.test(d.nodeName ?? "") ? d.nodeName.slice(0, 60) : (d.nodeName ?? "").split(" ")[0], stack].filter((x) => x !== undefined && x !== "").join(" | ");
          tally.set(key, (tally.get(key) ?? 0) + 1);
        }
        console.log(`  pass of ${count(p)} elements; causes since the previous pass:`);
        for (const [key, n] of [...tally].sort((a, b) => b[1] - a[1]).slice(0, Number(process.env.PROBE_WHY_TOP ?? 14))) console.log(`      ${n}x ${key}`);
      }
      previous = p.ts + (p.dur ?? 0);
    }
  }
  await page.close();
}

main().catch((e) => { console.error(e); process.exit(1); });
