// Verifier capture of CR-736: the page fragments the probe wrote, with the preview stylesheet and the
// Light Modern theme variables, in headless Chromium.
// Run: node <this file> <headRoot> <docsDir> <outDir>
const fs = require("node:fs");
const path = require("node:path");

const [headRoot, docs, out] = process.argv.slice(2).map((p) => path.resolve(p));
const { chromium } = require(path.join(headRoot, "node_modules/playwright-core"));
const { THEMES } = require(path.join(headRoot, "out/test/visual/themes.js"));
const css = fs.readFileSync(path.join(headRoot, "out/bundle/preview.css"), "utf8");
const variables = Object.entries(THEMES.find((theme) => theme.id === "light").variables).map(([n, v]) => `${n}: ${v};`).join("\n");

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 640, height: 560 } });
    for (const [name, doc, side] of [["case2-before", "C5-example", "base"], ["case2-after", "C5-example", "head"],
      ["card-before", "C5-card", "base"], ["card-after", "C5-card", "head"],
      ["included-before", "C7-included-C5-blank-lines", "base"], ["included-after", "C7-included-C5-blank-lines", "head"]]) {
      const fragment = fs.readFileSync(path.join(docs, doc, `${side}.html`), "utf8");
      await page.setContent(`<!doctype html><html lang="en"><head><meta charset="utf-8"><style>${css}</style>`
        + `<style>body {\n${variables}\n}</style></head><body class="vscode-light"><main id="sphinx-myst-preview-content">${fragment}</main></body></html>`);
      const size = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.scrollHeight, document.body.getBoundingClientRect().height]);
      console.log(name, "page size", size.join(" x "));
      await page.screenshot({ path: path.join(out, `${name}.png`) });
      console.log(name, "captured");
    }
  } finally {
    await browser.close();
  }
})();
