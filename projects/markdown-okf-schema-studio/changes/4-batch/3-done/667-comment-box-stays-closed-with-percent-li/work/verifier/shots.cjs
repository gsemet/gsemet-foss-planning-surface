// Verifier before/after screenshots: a real selection, then a press on Comment.
// The harness page has no VS Code theme: opaque theme variables are set so the popups do not show through.
// Usage (from a worktree root): node --import ./scripts/register-myst-patches.mjs <this> <treeRoot> <outPng>
"use strict";
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const req = (p) => require(path.join(root, "out", p));
const { buildPage, drawn, openPage } = req("test/page/chromiumPage.js");
const { boundary } = req("test/page/textGripsPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));
const C = "#sphinx-myst-preview-content";

(async () => {
  const browser = await chromium.launch();
  const source = "Alpha words here.\n\nSome **bold** words.\n\n% a comment line\n";
  const page = await openPage(browser, await buildPage(source));
  await page.evaluate(() => { for (const [name, value] of Object.entries({ "editor-background": "#fff", "editorWidget-background": "#f3f3f3",
    "input-background": "#fff", "button-background": "#0060c0", "button-foreground": "#fff" })) document.documentElement.style.setProperty("--studio-" + name, value); });
  const a = await boundary(page, `${C} > p:nth-of-type(2)`, 10);
  const b = await boundary(page, `${C} > p:nth-of-type(2)`, 15);
  await page.mouse.move(a.x, a.y);
  await page.mouse.down();
  await page.mouse.move(b.x, b.y, { steps: 5 });
  await page.mouse.up();
  await drawn(page);
  await page.click("[data-okf-comment-create]");
  await page.waitForTimeout(1000);
  await drawn(page);
  console.log("box open:", (await page.$("[data-okf-comment-compose-input]")) !== null);
  await page.screenshot({ path: process.argv[3], clip: { x: 0, y: 0, width: 420, height: 280 } });
  await browser.close();
})();
