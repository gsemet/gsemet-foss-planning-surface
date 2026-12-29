// Verifier probe: the `/` menu on the built preview page in Chromium, `node probe7.cjs <root>`.
// The menu opens only after a space, so the query is typed at `one |two` (offset 4).
const path = require("node:path");

const root = path.resolve(process.argv[2]);
const load = (file) => require(path.join(root, "out", file));
const { buildPage, drawn, hintOver, openPage, TIMEOUT_MS } = load("test/page/chromiumPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

async function editor(browser) {
  const page = await openPage(browser, await buildPage("one two\n\nNext.\n"));
  await page.click("[data-sphinx-preview-edit-toggle]");
  await hintOver(page);
  await drawn(page);
  await page.click("#sphinx-myst-preview-content > p");
  await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewEditOpen"), undefined, { timeout: TIMEOUT_MS });
  const request = await page.evaluate(() => window.__posted.find((m) => m.type === "previewEditOpen"));
  await page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
    type: "previewEditSource", documentId: request.documentId, revision: request.revision, requestId: request.requestId,
    editId: request.editId, originalText: "one two\n",
  });
  await page.waitForSelector(".sphinx-preview-block-editor textarea", { timeout: TIMEOUT_MS });
  await drawn(page);
  await page.evaluate(() => {
    const box = document.querySelector(".sphinx-preview-block-editor textarea");
    box.focus();
    box.setSelectionRange(4, 4);
  });
  return page;
}

const value = (page) => page.evaluate(() => document.querySelector(".sphinx-preview-block-editor textarea").value);
const selected = (page) => page.evaluate(() => {
  const box = document.querySelector(".sphinx-preview-block-editor textarea");
  return box.value.slice(box.selectionStart, box.selectionEnd);
});

(async () => {
  const browser = await chromium.launch();
  try {
    for (const query of ["/mermaid", "/table", "/collapsible"]) {
      const page = await editor(browser);
      await page.keyboard.type(query);
      await drawn(page);
      await page.keyboard.press("Enter");
      await drawn(page);
      console.log(`"one |two" then ${query} Enter: ${JSON.stringify(await value(page))} selected=${JSON.stringify(await selected(page))}`);
      await page.evaluate(() => document.execCommand("undo"));
      await drawn(page);
      console.log(`  after one native undo: ${JSON.stringify(await value(page))}`);
      await page.context().close();
    }
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1500)); process.exitCode = 1; });
