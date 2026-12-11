/* The same drag on a picture during the toolbar's load hint and after it, with the repository's page-test helpers. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const tree = process.argv[2];
const { chromium } = require(path.join(tree, "node_modules", "playwright-core"));
const { buildPage, openPage, hintOver, drawn } = require(path.join(tree, "out", "test", "page", "chromiumPage"));

(async () => {
  const first = await buildPage("Text.\n");
  const root = path.dirname(first);
  fs.writeFileSync(path.join(root, "big.svg"),
    '<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900"><rect width="1600" height="900" fill="#456"/></svg>\n');
  fs.writeFileSync(path.join(root, "small.svg"), "<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"200\" height=\"100\"><rect width=\"200\" height=\"100\" fill=\"#456\"/></svg>\n");
  const pagePath = await buildPage("Words before ![Big](big.svg) and after, with ![Small](small.svg).\n\nOutside text.\n", undefined, first);
  const browser = await chromium.launch();
  try {
    for (const during of [true, false]) {
      const page = await openPage(browser, pagePath);
      if (during) await page.waitForFunction(() => document.querySelector("[data-sphinx-preview-toolbar-hint]")
        && !document.querySelector("[data-sphinx-preview-toolbar-animating]"));
      else await hintOver(page);
      await drawn(page);
      const picture = page.locator('img[alt="Small"]');
      await picture.evaluate((element) => element.decode());
      await picture.evaluate((element) => element.scrollIntoView({ block: "center" }));
      await drawn(page);
      const r = await picture.boundingBox();
      await page.mouse.move(r.x + r.width * 0.1, r.y + r.height * 0.1);
      await page.mouse.down();
      const pressedTop = (await picture.boundingBox()).y;
      await page.mouse.move(r.x + r.width * 0.9, r.y + r.height * 0.9, { steps: 6 });
      await page.mouse.up();
      await drawn(page);
      let frame = "none";
      if (await page.$("[data-okf-comment-compose]")) {
        await page.fill("[data-okf-comment-compose-input]", "x");
        await page.click("[data-okf-comment-compose-save]");
        frame = JSON.stringify(await page.evaluate(() => window.__posted.filter((m) => m.type === "previewCommentCreate").at(-1).target.frames[0]));
      }
      console.log(`${during ? "during" : "after"} the load hint: picture top ${Math.round(r.y)} before the press, ${Math.round(pressedTop)} at it; pressed at native y 10; frame ${frame}`);
      await page.close();
    }
  } finally {
    await browser.close();
    fs.rmSync(root, { recursive: true, force: true });
  }
})().catch((error) => { console.error(error); process.exit(1); });
