// where does a drag point land: elementFromPoint and caretRangeFromPoint. node ... debug.cjs <root>
"use strict";
const path = require("node:path");
const ROOT = path.resolve(process.argv[2]);
const req = require("node:module").createRequire(ROOT + "/package.json");
const { chromium } = req("playwright-core");
const { buildPage, openPage } = require(path.join(ROOT, "out/test/page/chromiumPage"));
(async () => {
  const browser = await chromium.launch();
  const page = await openPage(browser, await buildPage("Intro.\n\n:::{note}\nsee words now\n:::\n\nAfter.\n"));
  await page.setViewportSize({ width: 900, height: 1400 });
  console.log(await page.evaluate(() => {
    const root = document.querySelector("#sphinx-myst-preview-content");
    const p = [...root.querySelectorAll("p")].find((e) => e.textContent.startsWith("see "));
    const range = document.createRange();
    range.setStart(p.firstChild, 0); range.setEnd(p.firstChild, 1);
    const r = range.getClientRects()[0];
    const el = document.elementFromPoint(r.left + 0.5, r.top + r.height / 2);
    return JSON.stringify({ rect: [r.left, r.top, r.width, r.height], hit: el && el.outerHTML.slice(0, 200), p: p.outerHTML.slice(0, 300), parent: p.parentElement.outerHTML.slice(0, 500) });
  }));
  const r = await page.evaluate(() => {
    const p = [...document.querySelectorAll("#sphinx-myst-preview-content p")].find((e) => e.textContent.startsWith("see "));
    const range = document.createRange(); range.setStart(p.firstChild, 4); range.setEnd(p.firstChild, 9);
    const b = range.getBoundingClientRect();
    window.__ev = [];
    for (const n of ["mousedown", "mouseup", "selectionchange", "dragstart", "selectstart"]) document.addEventListener(n, (e) => window.__ev.push(n + ":" + (window.getSelection().toString())), true);
    return [b.left, b.right, b.top + b.height / 2];
  });
  await page.mouse.move(r[0] + 0.5, r[2]); await page.mouse.down(); await page.mouse.move(r[1] - 0.5, r[2], { steps: 8 }); await page.mouse.up();
  console.log(await page.evaluate(() => JSON.stringify({ sel: window.getSelection().toString(), ev: window.__ev, y: window.scrollY })));
  await page.screenshot({ path: process.argv[3] });
  await browser.close();
  process.exit(0);
})();
