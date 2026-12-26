// probe-opened.js <worktree> <runs>: says whether the toolbar's load hint is still open when openPage
// returns, and how long hintOver then waits. Prints no path.
const path = require("node:path");
const fs = require("node:fs");
const [wt, runs] = [process.argv[2], Number(process.argv[3] || 20)];
(async () => {
  const { chromium } = require(path.join(wt, "node_modules/playwright-core"));
  const { buildPage, openPage, hintOver, closePages } = require(path.join(wt, "out/test/page/chromiumPage.js"));
  const pagePath = await buildPage("Intro.\n\n- First item\n- ![alt text](a.png)\n- Third\n");
  const browser = await chromium.launch();
  let open = 0;
  const waits = [];
  for (let run = 0; run < runs; run++) {
    const page = await openPage(browser, pagePath);
    if (await page.evaluate(() => document.documentElement.hasAttribute("data-sphinx-preview-toolbar-hint"))) open++;
    const started = Date.now();
    await hintOver(page);
    waits.push(Date.now() - started);
    await closePages(browser);
  }
  console.log(`runs=${runs} hint open when openPage returns=${open} hintOver waited ${Math.min(...waits)}..${Math.max(...waits)} ms`);
  await browser.close();
  fs.rmSync(path.dirname(pagePath), { recursive: true, force: true, maxRetries: 5 });
})();
