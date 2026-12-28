// Reads the two use case pages of the built requirements site in Chromium and prints their text.
// Arguments: the worktree, the folder for the screenshots.
const path = require("node:path");
const { pathToFileURL } = require("node:url");

const [worktree, out] = process.argv.slice(2);
const { chromium } = require(path.join(worktree, "node_modules", "playwright-core"));

(async () => {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1100, height: 900 } });
    for (const id of ["StRS-MDOKFSTUDIO-MDEXT-001", "StRS-MDOKFSTUDIO-MDEXT-002"]) {
      const file = path.join(worktree, "out", "requirements-chunks", "markdown-extensions", id, "index.html");
      await page.goto(pathToFileURL(file).href, { waitUntil: "load" });
      await page.waitForTimeout(1500);
      await page.evaluate(() => document.querySelectorAll("details").forEach((d) => { d.open = true; }));
      console.log(`===== ${id}`);
      console.log(await page.locator("body").innerText());
      await page.screenshot({ path: path.join(out, `${id}.png`), fullPage: true });
    }
  } finally {
    await browser.close();
  }
})();
