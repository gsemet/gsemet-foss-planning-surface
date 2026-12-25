// A made page with no meta charset: an ASCII first part, then UTF-8 text, opened as a file in Chromium
// with and without a byte order mark. Writes its two pages under work/scratch.
// usage: node bom-made-page.cjs <worktree> <scratch folder>
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");

const [worktree, scratch] = process.argv.slice(2);
const { chromium } = require(path.join(worktree, "node_modules/playwright-core"));

(async () => {
  const folder = path.join(scratch, "bom-made-page");
  fs.mkdirSync(folder, { recursive: true });
  const html = `<html><head></head><body><!--${"a ".repeat(200_000)}--><p>\u00e9t\u00e9</p></body></html>`;
  const browser = await chromium.launch();
  try {
    for (const [name, text] of [["without-mark", html], ["with-mark", `\uFEFF${html}`]]) {
      const file = path.join(folder, `${name}.html`);
      fs.writeFileSync(file, text);
      const page = await browser.newPage();
      await page.goto(pathToFileURL(file).href);
      const seen = await page.evaluate(() => ({ characterSet: document.characterSet, text: document.querySelector("p").textContent }));
      console.log(`${name}: ${JSON.stringify(seen)}`);
      await page.close();
    }
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
