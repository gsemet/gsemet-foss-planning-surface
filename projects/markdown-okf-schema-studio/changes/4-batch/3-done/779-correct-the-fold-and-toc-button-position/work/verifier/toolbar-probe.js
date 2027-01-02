// Verifier probe: draws the real preview page of the head in Chromium and reads where each toolbar
// button lands on screen. argv: <worktree> <temp folder> <png out>
"use strict";
const fs = require("node:fs");
const path = require("node:path");

const [worktree, temp, png] = process.argv.slice(2);
fs.mkdirSync(temp, { recursive: true });
process.env.TEMP = temp;
process.env.TMP = temp;
process.env.STUDIO_REQUIRE_CHROMIUM = "1";

const { pathToFileURL } = require("node:url");
const built = (...parts) => require(path.join(worktree, "out", ...parts));
const harness = built("test", "page", "chromiumPage.js");
const { buildPreviewWebviewHtml } = built("src", "session", "webview.js");
const { pageText } = built("src", "core", "preview", "pageParts.js");
const { createNodeFileSystem } = built("src", "node-services", "nodeFileSystem.js");
const { fakeAssetResolver } = built("test", "shared", "fakeAssets.js");

// The extension's own page builder, with the shipped bundle of the worktree (out/bundle) as its
// script and style sheet. The document is given as HTML: the toolbar does not depend on it.
async function buildPage() {
  const root = fs.mkdtempSync(path.join(temp, "page-"));
  const documentPath = path.join(root, "doc.md");
  const html = "<section><h1>Title</h1><p>Text.</p><section><h2>Section</h2><p>Text.</p></section></section>";
  const assets = fakeAssetResolver({ cspSource: "file:", url: (f) => pathToFileURL(f).href, extensionRoot: worktree });
  const result = await buildPreviewWebviewHtml(createNodeFileSystem(), html, root, assets, {
    activeSourceFile: documentPath, documentId: pathToFileURL(documentPath).toString(), revision: 1, requestId: 1,
    previewThemeMode: "cream", commentsEnabled: true,
  }, root, undefined, 800, [], "builtin", false);
  const pagePath = path.join(root, "page.html");
  built("test", "page", "pageWait.js").writePageFile(pagePath, pageText(result));
  return pagePath;
}

(async () => {
  const browser = await harness.launch({ skip: () => undefined });
  try {
    const page = await harness.openPage(browser, await buildPage(), async (tab) => {
      tab.on("console", (message) => console.log("console:", message.text().slice(0, 300)));
      tab.on("pageerror", (error) => console.log("pageerror:", String(error).slice(0, 300)));
      tab.on("requestfailed", (request) => console.log("failed:", path.basename(request.url())));
    });
    await page.setViewportSize({ width: 900, height: 500 });
    const collapse = page.locator("[data-sphinx-preview-toolbar-collapse]");
    console.log("collapse expanded at load:", await collapse.getAttribute("aria-expanded"));
    if (await collapse.getAttribute("aria-expanded") === "false") await collapse.click();
    await harness.hintOver(page);
    await harness.drawn(page);
    const buttons = await page.locator("[data-sphinx-preview-toolbar] button").evaluateAll((found) => found.map((button) => {
      const box = button.getBoundingClientRect();
      return {
        label: button.getAttribute("aria-label"), x: Math.round(box.x), y: Math.round(box.y), shown: box.width > 0 && box.height > 0,
        row: button.closest("[data-sphinx-preview-toolbar-row]")?.getAttribute("data-sphinx-preview-toolbar-row"),
      };
    }));
    // Visual rows come from the drawn positions, not from the markup.
    const tops = [...new Set(buttons.filter((b) => b.shown).map((b) => b.y))].sort((a, b) => a - b);
    console.log("visual rows:", tops.length);
    tops.forEach((top, index) => console.log(`row ${index + 1} (y=${top}): ` + buttons.filter((b) => b.shown && b.y === top)
      .sort((a, b) => a.x - b.x).map((b) => `${b.label} [x=${b.x}, ${b.row}]`).join(" | ")));
    const rowOf = (pattern) => tops.indexOf(buttons.find((b) => pattern.test(b.label)).y) + 1;
    console.log("Fold row:", rowOf(/^(Fold|Unfold) all/), "TOC row:", rowOf(/table of contents/), "Width row:", rowOf(/^Width/),
      "Theme row:", rowOf(/theme/i));
    await page.mouse.move(20, 450);
    await page.evaluate(() => document.activeElement?.blur());
    await page.waitForTimeout(1500);
    const box = await page.locator("[data-sphinx-preview-toolbar]").boundingBox();
    await page.screenshot({ path: png, clip: { x: box.x - 8, y: box.y - 8, width: box.width + 16, height: box.height + 16 }, scale: "device" });
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(error); process.exit(1); });
