// Coder r4: `node glyphs.cjs <worktree> <out.png> <variant>...`, after the v60/v61 pages are rendered.
// The bar above a rule, light and dark, at 70/100/200 %, 8 px per CSS px. A variant is `name=css`.
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const [root, out, ...variants] = process.argv.slice(2);
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));
(async () => {
  const browser = await chromium.launch();
  const rows = [];
  try {
    for (const variant of variants) {
      const [name, ...css] = variant.split("=");
      for (const theme of ["light", "dark"]) {
        const cells = [];
        for (const zoom of (process.env.ZOOMS ?? "70,100,200").split(",").map(Number)) {
          const page = await browser.newPage({ viewport: { width: 900, height: 700 }, deviceScaleFactor: 8 });
          await page.goto(pathToFileURL(path.join(root, "out/reports/visual/pages", `110-delete-block-bar-rule--${theme}--sticky-3--default.html`)).href);
          await page.waitForTimeout(700);
          await page.evaluate(([z, sheetText]) => {
            document.documentElement.style.setProperty("--sphinx-preview-zoom", String(z / 100));
            document.documentElement.setAttribute("data-sphinx-preview-zoom", String(z));
            const sheet = new CSSStyleSheet(); sheet.replaceSync(sheetText);
            document.adoptedStyleSheets = [...document.adoptedStyleSheets, sheet];
          }, [zoom, css.join("=")]);
          if (await page.getAttribute("html", "data-sphinx-preview-edit-mode") !== "on") await page.click("[data-sphinx-preview-edit-toggle]");
          await page.locator("#sphinx-myst-preview-content p:nth-of-type(2)").hover({ position: { x: 300, y: 8 } });
          await page.waitForTimeout(400);
          const clip = await page.evaluate(() => {
            const point = document.querySelector("#sphinx-myst-preview-content p:nth-of-type(2)").nextElementSibling;
            const boxes = [...point.querySelectorAll("button")].map((b) => b.getBoundingClientRect());
            const left = Math.min(...boxes.map((b) => b.left)) - 4, top = Math.min(...boxes.map((b) => b.top)) - 4;
            return { x: left, y: top, width: Math.max(...boxes.map((b) => b.right)) + 4 - left, height: Math.max(...boxes.map((b) => b.bottom)) + 4 - top };
          });
          cells.push({ zoom, data: (await page.screenshot({ clip })).toString("base64") });
          await page.close();
        }
        rows.push({ label: `${name} ${theme}`, cells });
      }
    }
    const sheet = await browser.newPage({ viewport: { width: 400, height: 300 } });
    await sheet.setContent(`<body style="margin:0;background:#888;font:14px sans-serif">` + rows.map((row) =>
      `<div style="display:flex;gap:16px;align-items:center;margin:8px;white-space:nowrap"><b style="width:110px;flex:none">${row.label}</b>`
      + row.cells.map((c) => `<span style="flex:none">${c.zoom} %</span><img src="data:image/png;base64,${c.data}" style="zoom:${Number(process.env.SHOW ?? (c.zoom === 200 ? 0.25 : 0.5))};flex:none">`).join("") + "</div>").join("") + "</body>");
    fs.writeFileSync(out, await sheet.screenshot({ fullPage: true }));
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1200)); process.exitCode = 1; });
