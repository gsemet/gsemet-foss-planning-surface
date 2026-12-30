// Composes the four rule-bar captures into one enlarged image: base left, head right; light above dark.
// `node crop-bars.cjs <checkout root> <evidence folder>`
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require(require.resolve("playwright-core", { paths: [path.resolve(process.argv[2])] }));
const folder = path.resolve(process.argv[3]);
const FILES = ["before-fa2bc1a-rule-bar-light", "after-112aa57-rule-bar-light", "before-fa2bc1a-rule-bar-dark", "after-112aa57-rule-bar-dark"];
(async () => {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    const data = FILES.map((name) => fs.readFileSync(path.join(folder, `c10-${name}.png`)).toString("base64"));
    const png = await page.evaluate(async (images) => {
      const [x, y, w, h, scale, gap] = [96, 318, 160, 56, 6, 12];
      const canvas = Object.assign(document.createElement("canvas"), { width: 2 * w * scale + gap, height: 2 * h * scale + gap });
      const context = canvas.getContext("2d");
      context.fillStyle = "#e0007a";
      context.fillRect(0, 0, canvas.width, canvas.height);
      context.imageSmoothingEnabled = false;
      for (const [index, source] of images.entries()) {
        const image = new Image();
        image.src = `data:image/png;base64,${source}`;
        await image.decode();
        context.drawImage(image, x, y, w, h, (index % 2) * (w * scale + gap), Math.floor(index / 2) * (h * scale + gap), w * scale, h * scale);
      }
      return canvas.toDataURL("image/png").split(",")[1];
    }, data);
    fs.writeFileSync(path.join(folder, "c10-crop-fa2bc1a-112aa57-bars.png"), Buffer.from(png, "base64"));
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 800)); process.exitCode = 1; });
