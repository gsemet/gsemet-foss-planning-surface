// probe-picture.js <worktree>: opens the page of the comment test "an image alone in a list item or
// first on its line" as that test builds it (a.png written beside the page) and says whether the
// picture loads. Prints no path.
const path = require("node:path");
const fs = require("node:fs");
const wt = process.argv[2];
(async () => {
  const { chromium } = require(path.join(wt, "node_modules/playwright-core"));
  const { buildPage, openPage } = require(path.join(wt, "out/test/page/chromiumPage.js"));
  const test = fs.readFileSync(path.join(wt, "test/page/commentInContainerInChromium.test.ts"), "utf8");
  const declared = /const PICTURE\s*=\s*([\s\S]*?);\r?\n/u.exec(test)[1];
  const picture = [...declared.matchAll(/["'`]([^"'`]*)["'`]/gu)].map((m) => m[1]).join("");
  const browser = await chromium.launch();
  for (const source of ["Intro.\n\n- First item\n- ![alt text](a.png)\n- Third\n",
    "Intro.\n\n- First\n- [![alt text](a.png)](b.md)\n"]) {
    const pagePath = await buildPage(source);
    fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(picture, "base64"));
    const page = await openPage(browser, pagePath);
    const state = await page.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content img")]
      .map((i) => ({ complete: i.complete, naturalWidth: i.naturalWidth, naturalHeight: i.naturalHeight,
        drawnHeight: i.getBoundingClientRect().height, loading: i.loading })));
    console.log(JSON.stringify(source.split("\n").slice(2, 4)), "when openPage returns:", JSON.stringify(state));
    await page.close();
  }
  await browser.close();
})();
