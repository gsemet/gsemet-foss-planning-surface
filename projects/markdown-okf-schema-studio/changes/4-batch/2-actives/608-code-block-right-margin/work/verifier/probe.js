// Verifier probe of CR-608: the real preview (render pipeline, shipped stylesheet, page runtime) in
// Chromium. Run with cwd = a compiled worktree (base or head):
//   node --import ./scripts/register-myst-patches.mjs <this file> <base|head> <out dir>
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { pathToFileURL } = require("node:url");

const root = process.cwd();
const [label, outDir] = process.argv.slice(2);
const load = (p) => require(path.join(root, p));
const { chromium } = load("node_modules/playwright-core");
const { renderPreviewDocument } = load("out/src/core/render/renderPipeline");
const { createNodeFileSystem } = load("out/src/node-services/nodeFileSystem");
const { buildPreviewWebviewHtml } = load("out/src/session/webview");
const { fakeAssetResolver } = load("out/test/shared/fakeAssets");
const { pinTestFonts } = load("out/test/page/pinnedFont");
const { pageRuntimeScript } = load("out/test/page/runtimeHarness");
const { readPng, colourAt, sameColour } = load("out/test/page/pngPixels");

const evidence = path.join(outDir, "evidence");
fs.mkdirSync(evidence, { recursive: true });

async function openPage(browser, markdown, { theme = "dark", dark = true, numbers = true, pane = 460, scale = 1 } = {}) {
  const tmp = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "verify-margin-")));
  const workspace = path.join(tmp, "workspace");
  fs.mkdirSync(workspace, { recursive: true });
  const documentPath = path.join(workspace, "code.md");
  fs.writeFileSync(documentPath, markdown);
  fs.mkdirSync(path.join(tmp, "out", "bundle"), { recursive: true });
  fs.writeFileSync(path.join(tmp, "out", "bundle", "preview.js"), pageRuntimeScript());
  const rendered = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => markdown },
    workspaceRoot: workspace, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin",
  });
  const assets = fakeAssetResolver({ cspSource: "file:", url: (f) => pathToFileURL(f).href, extensionRoot: tmp });
  const bundle = { ...assets, bundleUri: (...s) => (s[0] === "preview.js" ? assets.bundleUri(...s) : undefined) };
  const context = {
    activeSourceFile: documentPath, documentId: pathToFileURL(documentPath).toString(), revision: 1, requestId: 1,
    previewThemeMode: theme,
    initialViewPreferences: { zoom: 100, widthMode: "margin", toc: false, incomingChanges: true, comments: true, toolbarCollapsed: true },
    "codeBlocks.darkBackground": dark, "codeBlocks.lineNumbers": numbers,
  };
  const built = await buildPreviewWebviewHtml(createNodeFileSystem(), rendered.html, workspace, bundle, context,
    workspace, undefined, undefined, true, [], "builtin");
  const pagePath = path.join(tmp, "page.html");
  fs.writeFileSync(pagePath, built.html);
  const page = await browser.newPage({ viewport: { width: pane, height: 900 }, deviceScaleFactor: scale });
  await page.addInitScript(() => {
    window.acquireVsCodeApi = () => ({ getState: () => ({}), setState: () => undefined, postMessage: () => undefined });
  });
  await page.goto(pathToFileURL(pagePath).href);
  await pinTestFonts(page);
  await page.waitForFunction(() => document.documentElement.getAttribute("data-sphinx-preview-width") === "margin");
  await settle(page);
  return { page, close: async () => { await page.close(); fs.rmSync(tmp, { recursive: true, force: true }); } };
}
const settle = (page) => page.evaluate(async () => {
  await document.fonts.ready;
  await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
});
const setMode = async (page, mode) => {
  for (let i = 0; i < 3; i += 1) {
    if (await page.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-width")) === mode) break;
    await page.evaluate(() => document.querySelector("[data-sphinx-preview-width-toggle]").click());
    await settle(page);
  }
  await settle(page);
  const got = await page.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-width"));
  if (got !== mode) throw new Error(`width mode ${mode} not reached: ${got}`);
};

const PRE = "#sphinx-myst-preview-content pre";
/** Scrolls block `at` to the fraction `where` of its scroll range and reads it. */
async function read(page, at, where) {
  await page.evaluate(({ at, where, PRE }) => {
    const pre = document.querySelectorAll(PRE)[at];
    pre.scrollIntoView({ block: "center" });
    pre.scrollLeft = Math.round(where * (pre.scrollWidth - pre.clientWidth));
  }, { at, where, PRE });
  await page.mouse.move(0, 0);
  await settle(page);
  const g = await page.evaluate(({ at, PRE }) => {
    const pre = document.querySelectorAll(PRE)[at];
    const code = pre.querySelector("code");
    const box = pre.getBoundingClientRect();
    const style = getComputedStyle(pre);
    const wrapper = pre.parentElement.tagName === "FIGURE" ? pre.parentElement : pre;
    let textRight = 0, textWidth = 0;
    const walker = document.createTreeWalker(code, NodeFilter.SHOW_TEXT);
    for (let n = walker.nextNode(); n; n = walker.nextNode()) {
      const range = document.createRange(); range.selectNodeContents(n);
      for (const r of range.getClientRects()) textRight = Math.max(textRight, r.right);
    }
    const codeRect = code.getBoundingClientRect();
    const name = pre.querySelector(".myst-code-filename");
    const lines = [...code.querySelectorAll(".myst-code-line")];
    return {
      kind: (/([a-z]+)_start/.exec(code.textContent) || [, "other"])[1],
      display: style.display,
      children: [...pre.children].map((c) => `${c.tagName.toLowerCase()}.${c.className}`.slice(0, 50)),
      em: parseFloat(style.fontSize),
      box: { x: box.left, y: box.top, w: box.width, h: box.height },
      wrapperW: wrapper.getBoundingClientRect().width,
      innerLeft: box.left + pre.clientLeft, innerRight: box.left + pre.clientLeft + pre.clientWidth,
      clientWidth: pre.clientWidth, scrollWidth: pre.scrollWidth, scrollLeft: pre.scrollLeft,
      textRight,
      codeTop: (name || code).getBoundingClientRect().top,
      codeBottom: Math.min(codeRect.bottom, box.top + pre.clientTop + pre.clientHeight),
      barAndBorders: pre.offsetHeight - pre.clientHeight,
      lineHeight: parseFloat(style.lineHeight),
      lineHeights: [...new Set(lines.map((l) => Math.round(l.getBoundingClientRect().height * 10) / 10))],
      pageOverflow: document.documentElement.scrollWidth - window.innerWidth,
    };
  }, { at, PRE });
  // Pixels: distance from the inner right edge to the rightmost drawn thing over the code rows.
  const width = Math.min(80, Math.floor(g.clientWidth));
  const clip = { x: Math.floor(g.innerRight) - width, y: Math.ceil(g.codeTop), width, height: Math.max(1, Math.floor(g.codeBottom) - Math.ceil(g.codeTop)) };
  const png = readPng(await page.screenshot({ clip }));
  let ink = -1;
  for (let y = 0; y < png.height; y += 1) {
    const edge = colourAt(png, png.width - 1, y);
    for (let x = png.width - 2; x > ink; x -= 1) {
      if (!sameColour(colourAt(png, x, y), edge, 3)) { ink = x; break; }
    }
  }
  g.drawnGap = ink < 0 ? width : width - (ink + 1);
  return g;
}

const long = (kind, start = "") => `${start}${kind}_start ${"abcdefghi ".repeat(14)}${kind}_end`;
const KINDS_DOC = [
  "---", "title: A title", "---", "", "# Code", "", ...Array.from({ length: 6 }, (_, i) => `Paragraph ${i + 1}.\n`),
  "```text", long("plain"), "```", "",
  "```python", long("numbered"), "done", "```", "",
  "```diff", long("diff", "+"), long("diff", "-"), long("diff", " "), "```", "",
  "```{code-block} python", ":emphasize-lines: 1", "", long("emphasized"), "done", "```", "",
  "```{code-block} python", ":filename: tools/promote.py", "", long("filenamed"), "done", "```", "",
  "```{code-block} text", ":caption: A caption", "", long("captioned"), "```", "",
  "```{code-block} python", ":linenos:", "", long("linenos"), "done", "```", "",
  "1. An item of a list", "", "   ```text", `   ${long("listed")}`, "   ```", "",
  "````{note}", "```text", long("admonished"), "```", "````", "",
  "```text", "short_start line", "```", "",
].join("\n");

async function matrix(browser, report) {
  for (const dark of [true, false]) {
    for (const numbers of [true, false]) {
      for (const theme of ["dark", "white"]) {
        const { page, close } = await openPage(browser, KINDS_DOC, { dark, numbers, theme });
        const count = await page.locator(PRE).count();
        for (const mode of ["margin", "auto", "full"]) {
          await setMode(page, mode);
          for (let at = 0; at < count; at += 1) {
            for (const [where, name] of [[0, "start"], [0.5, "middle"], [1, "end"]]) {
              const g = await read(page, at, where);
              report.matrix.push({ dark, numbers, theme, mode, at, position: name, ...g });
            }
          }
        }
        await close();
      }
    }
  }
}

/** Behaviour 5: lines around the room between the margins, no style touched. */
async function fit(browser, report) {
  for (const numbers of [false, true]) {
    const lengths = Array.from({ length: 16 }, (_, i) => 38 + i);
    const doc = ["# Fit", "", ...Array.from({ length: 6 }, (_, i) => `Paragraph ${i + 1}.\n`),
      ...lengths.flatMap((n) => ["```text", "x".repeat(n), "second", "```", ""])].join("\n");
    const { page, close } = await openPage(browser, doc, { numbers, pane: 900 });
    const narrow = [];
    await page.setViewportSize({ width: 460, height: 900 });
    await settle(page);
    for (const mode of ["margin", "auto"]) {
      for (const pane of [460, 900]) {
        await page.setViewportSize({ width: pane, height: 900 });
        await setMode(page, mode);
        const rows = await page.evaluate((PRE) => [...document.querySelectorAll(PRE)].map((pre) => {
          const text = pre.querySelector("code");
          const walker = document.createTreeWalker(text, NodeFilter.SHOW_TEXT);
          const node = walker.nextNode();
          const range = document.createRange();
          range.setStart(node, 0);
          range.setEnd(node, node.data.split("\n")[0].length);
          const rect = range.getBoundingClientRect();
          const box = pre.getBoundingClientRect();
          const em = parseFloat(getComputedStyle(pre).fontSize);
          return {
            chars: node.data.split("\n")[0].length, line: rect.width, lead: rect.left + pre.scrollLeft - (box.left + pre.clientLeft),
            em, clientWidth: pre.clientWidth, scrollWidth: pre.scrollWidth, width: box.width,
            pageOverflow: document.documentElement.scrollWidth - window.innerWidth,
          };
        }), PRE);
        narrow.push({ mode, pane, rows });
      }
    }
    report.fit.push({ numbers, runs: narrow });
    await close();
  }
}

/** Behaviour 4 and 5: Copy button, scroll kept across width modes, find reveals a match clear of the margin. */
async function features(browser, report) {
  const doc = ["# Features", "", ...Array.from({ length: 6 }, (_, i) => `Paragraph ${i + 1}.\n`),
    "```python", `${long("numbered")} ${long("tail")} zzneedle`, "done", "```", "",
    "```text", `${long("plain")} yyneedle trailing words after the match here`, "```", "",
    "```{code-block} text", ":filename: a/b.txt", "", long("filenamed"), "```", ""].join("\n");
  const { page, close } = await openPage(browser, doc);
  const out = { copy: [], scrollKept: [], find: [], left: [] };
  const count = await page.locator(PRE).count();
  for (let at = 0; at < count; at += 1) {
    const g = await read(page, at, 0);
    await page.mouse.move(g.box.x + g.box.w / 2, g.box.y + g.box.h / 2);
    const button = page.locator("[data-sphinx-preview-code-copy]");
    await button.waitFor({ state: "visible" });
    const b = await button.boundingBox();
    out.copy.push({ at, fromRight: g.box.x + g.box.w - (b.x + b.width), fromTop: b.y - g.box.y, box: g.box });
    await page.mouse.move(0, 0);
    await read(page, at, 0);
    // Left 60 px of the block at scroll start: inset and line numbers, to compare base and head.
    await page.screenshot({
      path: path.join(outDir, `left-${label}-${at}.png`),
      clip: { x: g.box.x, y: (await page.locator(PRE).nth(at).boundingBox()).y, width: 60, height: g.box.h - 12 },
    });
  }
  await page.evaluate((PRE) => { document.querySelectorAll(PRE)[1].scrollLeft = 150; }, PRE);
  for (const mode of ["margin", "auto", "full", "margin"]) {
    await setMode(page, mode);
    out.scrollKept.push({ mode, scrollLeft: await page.evaluate((PRE) => document.querySelectorAll(PRE)[1].scrollLeft, PRE) });
  }
  for (const [needle, at] of [["zzneedle", 0], ["yyneedle", 1]]) {
    await page.evaluate((PRE) => { document.querySelectorAll(PRE).forEach((p) => { p.scrollLeft = 0; }); }, PRE);
    await page.keyboard.press("Control+f");
    const input = page.locator("[data-find-input]");
    await input.fill("");
    await input.fill(needle);
    await page.waitForTimeout(600);
    out.find.push(await page.evaluate(({ needle, at, PRE }) => {
      const pre = document.querySelectorAll(PRE)[at];
      const walker = document.createTreeWalker(pre.querySelector("code"), NodeFilter.SHOW_TEXT);
      for (let n = walker.nextNode(); n; n = walker.nextNode()) {
        const i = n.data.indexOf(needle);
        if (i < 0) continue;
        const range = document.createRange(); range.setStart(n, i); range.setEnd(n, i + needle.length);
        const r = range.getBoundingClientRect();
        const left = pre.getBoundingClientRect().left + pre.clientLeft;
        return {
          needle, scrollLeft: pre.scrollLeft, em: parseFloat(getComputedStyle(pre).fontSize),
          clearOfRightBorder: left + pre.clientWidth - r.right, fromLeftBorder: r.left - left,
        };
      }
      return { needle, missing: true };
    }, { needle, at, PRE }));
  }
  report.features = out;
  await close();
}

/** A 1100 px pane, where Margin, Auto and Full width differ; and the blocks the spec leaves out. */
async function wideAndExcluded(browser, report) {
  for (const dark of [true, false]) {
    const { page, close } = await openPage(browser, KINDS_DOC.replace(/abcdefghi (?=abcdefghi)/g, "abcdefghi abcdefghi "), { dark, pane: 1100 });
    const count = await page.locator(PRE).count();
    for (const mode of ["margin", "auto", "full"]) {
      await setMode(page, mode);
      for (let at = 0; at < count; at += 1) {
        for (const [where, name] of [[0, "start"], [1, "end"]]) {
          report.wide.push({ dark, mode, at, position: name, ...(await read(page, at, where)) });
        }
      }
    }
    await close();
  }
  const doc = ["# Left out", "", "```{unknown-thing}", "word ".repeat(40), "```", "", "```mermaid", "flowchart LR", "  A -->", "```", ""].join("\n");
  const { page, close } = await openPage(browser, doc);
  await page.waitForTimeout(1500);
  report.excluded = await page.evaluate((PRE) => [...document.querySelectorAll(PRE)].map((pre) => ({
    parent: pre.parentElement.className, cls: pre.className, display: getComputedStyle(pre).display,
    whiteSpace: getComputedStyle(pre).whiteSpace, after: getComputedStyle(pre, "::after").content,
  })), PRE);
  await close();
}

// The block of the user's screenshot: dark, numbered, lines 7 and 13 long.
const SHOT_DOC = [
  "# A long line", "", ...Array.from({ length: 3 }, (_, i) => `Paragraph ${i + 1}.\n`),
  "```python",
  "def cached_download(url, expected_sha256):",
  "    path = cache_path(url)",
  "    if path.exists():",
  "        if sha256_of(path) == expected_sha256:",
  "            return path",
  "        path.unlink()",
  "    downloaded = download_file_in_cache(url, expected_sha256=expected_sha256, retries=3)",
  "    if downloaded is None:",
  "        raise DownloadError(url)",
  "    return downloaded",
  "",
  "def write_checksums(cache, checksums):",
  "    write_atomically(cache / \"checksums.json\", dumps(checksums, indent=2, sort_keys=True))",
  "```", "", "After the block.", "",
].join("\n");

async function shots(browser) {
  for (const [name, theme, dark] of [["dark", "dark", true], ["light", "white", false]]) {
    const { page, close } = await openPage(browser, SHOT_DOC, { theme, dark, scale: 2 });
    for (const [where, position] of [[0, "start"], [1, "end"]]) {
      const g = await read(page, 0, where);
      await page.screenshot({
        path: path.join(evidence, `${label}-${name}-numbered-${position}.png`),
        clip: { x: g.box.x - 8, y: g.box.y - 8, width: g.box.w + 16, height: g.box.h + 16 },
      });
    }
    await close();
  }
}

(async () => {
  const browser = await chromium.launch({ ignoreDefaultArgs: ["--hide-scrollbars"] });
  const report = { label, version: browser.version(), matrix: [], fit: [], features: null, wide: [], excluded: null };
  try {
    await shots(browser);
    await matrix(browser, report);
    await fit(browser, report);
    await features(browser, report);
    await wideAndExcluded(browser, report);
  } finally {
    await browser.close();
  }
  fs.writeFileSync(path.join(outDir, `probe-${label}.json`), JSON.stringify(report));
  console.log(`${label}: ${report.matrix.length} readings, Chromium ${report.version}`);
})().catch((error) => { console.error(error); process.exit(1); });
