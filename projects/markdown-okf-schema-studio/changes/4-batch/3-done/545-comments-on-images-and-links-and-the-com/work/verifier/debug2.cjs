// drag inside a note, a quote and a paragraph, twice; report the selection and DOM mutations. node ... debug2.cjs <root>
"use strict";
const path = require("node:path");
const ROOT = path.resolve(process.argv[2]);
const req = require("node:module").createRequire(ROOT + "/package.json");
const { chromium } = req("playwright-core");
const { buildPage, openPage, drawn } = require(path.join(ROOT, "out/test/page/chromiumPage"));
(async () => {
  const browser = await chromium.launch();
  for (const [name, md] of [["para", "Intro.\n\nsee words now\n"], ["note", "Intro.\n\n:::{note}\nsee words now\n:::\n\nAfter.\n"],
    ["quote", "Intro.\n\n> see words now\n"]]) {
    const page = await openPage(browser, await buildPage(md));
    await page.setViewportSize({ width: 900, height: 1400 });
    await drawn(page);
    await page.waitForTimeout(1000);
    for (const dy of [0, 2]) {
      const r = await page.evaluate(() => {
        const p = [...document.querySelectorAll("#sphinx-myst-preview-content p")].find((e) => e.textContent.startsWith("see "));
        const range = document.createRange(); range.setStart(p.firstChild, 4); range.setEnd(p.firstChild, 9);
        const b = range.getBoundingClientRect();
        window.getSelection().removeAllRanges();
        window.__m = [];
        new MutationObserver((l) => window.__m.push(...l.map((m) => m.type + " " + m.target.nodeName + " " + (m.attributeName || "")))).observe(document.body, { subtree: true, childList: true, attributes: true });
        return { l: b.left, r: b.right, y: b.top + b.height / 2, us: getComputedStyle(p).userSelect };
      });
      await page.mouse.move(r.l + 0.5, r.y + dy); await page.mouse.down(); await page.mouse.move(r.r - 0.5, r.y + dy, { steps: 8 }); await page.mouse.up();
      await drawn(page);
      console.log(name, dy, r.us, await page.evaluate(() => JSON.stringify({ sel: window.getSelection().toString(), m: window.__m.slice(0, 8), button: !!document.querySelector("[data-okf-comment-create]") })));
    }
    await page.close();
  }
  await browser.close();
  process.exit(0);
})();
