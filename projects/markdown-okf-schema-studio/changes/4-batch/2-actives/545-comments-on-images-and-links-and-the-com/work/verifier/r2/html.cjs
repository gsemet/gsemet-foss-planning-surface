// The shipped page's content markup for a written text, long attributes dropped:
// node --import <head>/scripts/register-myst-patches.mjs html.cjs <tree root> <results.json> <name filter>
"use strict";
const path = require("node:path");
const { createRequire } = require("node:module");
const [root, results, filter] = process.argv.slice(2);
const ROOT = path.resolve(root);
const { chromium } = createRequire(ROOT + "/package.json")("playwright-core");
const { buildPage, openPage, drawn } = require(path.join(ROOT, "out/test/page/chromiumPage"));
(async () => {
  const browser = await chromium.launch();
  try {
    for (const r of require(path.resolve(results))) {
      if (!new RegExp(filter).test(r.name) || !r.written) continue;
      const written = r.written.replaceAll("{S}", "<!-- COMMENT:t_1:start -->").replaceAll("{E}", "<!-- COMMENT:t_1:end -->");
      const page = await openPage(browser, await buildPage(written));
      await drawn(page);
      const html = await page.evaluate(() => {
        const c = document.querySelector("#sphinx-myst-preview-content").cloneNode(true);
        for (const e of [c, ...c.querySelectorAll("*")]) {
          for (const a of [...e.attributes]) {
            if (/^(data-sphinx-|tabindex|dir|data-okf-tag|src)/.test(a.name)) e.removeAttribute(a.name);
          }
        }
        return c.innerHTML;
      });
      console.log(`## ${r.name} ${JSON.stringify(r.written)}\n${html}`);
      await page.close();
    }
  } finally {
    await browser.close();
  }
  process.exit(0);
})().catch((e) => { console.error(e); process.exit(1); });
