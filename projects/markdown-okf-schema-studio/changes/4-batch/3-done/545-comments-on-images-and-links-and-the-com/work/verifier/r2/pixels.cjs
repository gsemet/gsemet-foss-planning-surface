// Where the page of a written text differs in pixels from the page of its source, no thread posted:
// node --import <head>/scripts/register-myst-patches.mjs pixels.cjs <tree root> <results.json> <name filter> <png dir>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const [root, results, filter, dir] = process.argv.slice(2);
const ROOT = path.resolve(root);
const { chromium } = createRequire(ROOT + "/package.json")("playwright-core");
const { buildPage, openPage, drawn } = require(path.join(ROOT, "out/test/page/chromiumPage"));
const PICTURE = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";
const THREAD = "<!-- COMMENT:t_1:thread\n{}\n-->\n";
(async () => {
  fs.mkdirSync(dir, { recursive: true });
  const browser = await chromium.launch();
  try {
    for (const r of require(path.resolve(results))) {
      if (!new RegExp(filter).test(r.name) || !r.written) continue;
      const written = r.written.replaceAll("{S}", "<!-- COMMENT:t_1:start -->").replaceAll("{E}", "<!-- COMMENT:t_1:end -->");
      const first = await buildPage(r.source);
      fs.writeFileSync(path.join(path.dirname(first), "a.png"), Buffer.from(PICTURE, "base64"));
      const shoot = async (markdown) => {
        const page = await openPage(browser, await buildPage(markdown, undefined, first));
        await page.setViewportSize({ width: 600, height: 500 });
        await page.waitForFunction(() => [...document.images].every((i) => i.complete));
        await drawn(page);
        await page.waitForTimeout(900);
        const png = await page.locator("#sphinx-myst-preview-content").screenshot({ animations: "disabled" });
        const boxes = await page.evaluate(() => {
          const c = document.querySelector("#sphinx-myst-preview-content");
          const top = c.getBoundingClientRect().top;
          return [...c.querySelectorAll("p,aside,blockquote,img,ul,table,.admonition-title")]
            .map((e) => `${e.tagName} y=${(e.getBoundingClientRect().top - top).toFixed(1)} h=${e.getBoundingClientRect().height.toFixed(1)}`);
        });
        await page.close();
        return { png, boxes };
      };
      const a = await shoot(r.source);
      const b = await shoot(written);
      fs.writeFileSync(path.join(dir, `${r.name}-source.png`), a.png);
      fs.writeFileSync(path.join(dir, `${r.name}-written.png`), b.png);
      console.log(`## ${r.name} pixelsSame=${a.png.equals(b.png)} boxesSame=${JSON.stringify(a.boxes) === JSON.stringify(b.boxes)}`);
      console.log("   source  " + a.boxes.join("; "));
      console.log("   written " + b.boxes.join("; "));
    }
  } finally {
    await browser.close();
  }
  process.exit(0);
})().catch((e) => { console.error(e); process.exit(1); });
