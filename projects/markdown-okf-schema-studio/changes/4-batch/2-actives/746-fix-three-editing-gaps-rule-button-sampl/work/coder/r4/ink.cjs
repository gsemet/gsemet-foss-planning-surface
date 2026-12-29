// Coder r4: `node ink.cjs <worktree>`, after the v60 page is rendered. Where the ink of each button glyph starts and
// ends, in CSS px from the top of its button box, before any cut (red glyph on a white button, overflow visible).
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const root = process.argv[2];
const asAuthored = process.argv[3] === "as-authored";
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));
const SCALE = 16;
(async () => {
  const browser = await chromium.launch();
  try {
    for (const zoom of [70, 100, 200]) {
      const page = await browser.newPage({ viewport: { width: 900, height: 700 }, deviceScaleFactor: SCALE });
      await page.goto(pathToFileURL(path.join(root, "out/reports/visual/pages/110-delete-block-bar-rule--light--sticky-3--default.html")).href);
      await page.waitForTimeout(700);
      await page.evaluate(([z, authored]) => {
        document.documentElement.style.setProperty("--sphinx-preview-zoom", String(z / 100));
        document.documentElement.setAttribute("data-sphinx-preview-zoom", String(z));
        const sheet = new CSSStyleSheet();
        sheet.replaceSync(`[data-sphinx-before-rule] button { ${authored ? "" : "overflow: visible !important; padding: 0 !important;"} color: #f00 !important; background: #fff !important; border-color: #fff !important; outline: none !important; }`);
        document.adoptedStyleSheets = [...document.adoptedStyleSheets, sheet];
      }, [zoom, asAuthored]);
      if (await page.getAttribute("html", "data-sphinx-preview-edit-mode") !== "on") await page.click("[data-sphinx-preview-edit-toggle]");
      await page.locator("#sphinx-myst-preview-content p:nth-of-type(2)").hover({ position: { x: 300, y: 8 } });
      await page.waitForTimeout(400);
      const buttons = page.locator("#sphinx-myst-preview-content p:nth-of-type(2) + .sphinx-preview-insert-point button:not(:first-child)");
      const facts = [];
      for (const button of await buttons.all()) {
        const box = await button.boundingBox();
        const clip = { x: box.x, y: box.y - 6, width: box.width, height: box.height + 12 };
        const data = (await page.screenshot({ clip })).toString("base64");
        const ink = await page.evaluate(async ([src, scale]) => {
          const image = new Image(); image.src = `data:image/png;base64,${src}`; await image.decode();
          const canvas = Object.assign(document.createElement("canvas"), { width: image.width, height: image.height });
          const context = canvas.getContext("2d"); context.drawImage(image, 0, 0);
          const { data: pixels } = context.getImageData(0, 0, image.width, image.height);
          let top = Infinity, bottom = -Infinity;
          for (let y = 0; y < image.height; y += 1) for (let x = 0; x < image.width; x += 1) {
            const i = (y * image.width + x) * 4;
            if (pixels[i] > 200 && pixels[i + 1] < 120 && pixels[i + 2] < 120) { top = Math.min(top, y); bottom = Math.max(bottom, y + 1); }
          }
          return { top: top / scale - 6, bottom: bottom / scale - 6 };
        }, [data, SCALE]);
        facts.push(`${await button.textContent()} ink ${ink.top.toFixed(2)}..${ink.bottom.toFixed(2)} in box 0..${box.height.toFixed(2)}`);
      }
      console.log(`${zoom} %: ${facts.join(" | ")}`);
      await page.close();
    }
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1200)); process.exitCode = 1; });
