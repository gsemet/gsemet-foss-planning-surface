// Verifier probe 10: are the glyphs of the three buttons in front of a rule whole? A screenshot of the bar with the
// CR's clip against the same bar with `overflow: visible` (nothing cut): a differing pixel is cut ink. Control:
// `overflow: hidden`, which cuts inside the border.
// `node --import ./scripts/register-myst-patches.mjs probe10.cjs <root>`
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const load = (file) => require(path.join(root, "out", file));
const { buildPage, drawn, hintOver, openPage } = load("test/page/chromiumPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));
const BUTTONS = ".sphinx-preview-insert-point[data-sphinx-before-rule] button.sphinx-preview-move, "
  + ".sphinx-preview-insert-point[data-sphinx-before-rule] button.sphinx-preview-delete";
const BODY = `${"A line.\n\n".repeat(5)}| a |\n| - |\n| b |\n\n---\n\nEnd.\n`;
(async () => {
  const browser = await chromium.launch();
  const newPage = browser.newPage.bind(browser);
  try {
    const built = await buildPage(BODY);
    for (const dpr of [1, 1.5, 2]) {
      browser.newPage = (options) => newPage({ ...options, deviceScaleFactor: dpr, bypassCSP: true });
      for (const zoom of [70, 100, 200]) {
        const page = await openPage(browser, built);
        await page.evaluate((value) => {
          document.documentElement.style.setProperty("--vscode-editor-font-size", "14px");
          document.documentElement.style.setProperty("--sphinx-preview-zoom", String(value / 100));
          document.documentElement.setAttribute("data-sphinx-preview-zoom", String(value));
        }, zoom);
        await page.click("[data-sphinx-preview-edit-toggle]");
        await hintOver(page);
        await page.addStyleTag({ content: ".sphinx-preview-insert-point button { opacity: 1 !important; transition: none !important; }" });
        await page.locator("#sphinx-myst-preview-content > hr").evaluate((hr) => hr.scrollIntoView({ block: "center" }));
        await page.mouse.move(700, 580);
        await drawn(page);
        const boxes = await page.evaluate((selector) => [...document.querySelectorAll(selector)].map((button) => {
          const { x, y, width, height } = button.getBoundingClientRect();
          return { name: button.getAttribute("aria-label"), x, y, width, height, overflow: getComputedStyle(button).overflow };
        }), BUTTONS);
        const clip = { x: boxes[0].x - 3, y: boxes[0].y - 4, width: boxes[2].x + boxes[2].width - boxes[0].x + 6, height: boxes[0].height + 14 };
        const shot = async (overflow) => {
          const tag = overflow ? await page.addStyleTag({ content: `${BUTTONS} { overflow: ${overflow} !important; }` }) : undefined;
          await drawn(page);
          const image = (await page.screenshot({ clip })).toString("base64");
          if (tag) await tag.evaluate((element) => element.remove());
          return image;
        };
        const images = { cut: await shot(), visible: await shot("visible"), hidden: await shot("hidden") };
        const diff = (a, b) => page.evaluate(async ([first, second, region, scale, list]) => {
          const read = async (data) => {
            const image = new Image();
            image.src = `data:image/png;base64,${data}`;
            await image.decode();
            const canvas = Object.assign(document.createElement("canvas"), { width: image.width, height: image.height });
            const context = canvas.getContext("2d");
            context.drawImage(image, 0, 0);
            return context.getImageData(0, 0, image.width, image.height);
          };
          const [p, q] = [await read(first), await read(second)];
          let count = 0, max = 0;
          const where = new Set();
          for (let i = 0; i < p.data.length; i += 4) {
            const delta = Math.max(...[0, 1, 2].map((c) => Math.abs(p.data[i + c] - q.data[i + c])));
            if (delta <= 8) continue;
            count += 1;
            max = Math.max(max, delta);
            const x = region.x + ((i / 4) % p.width) / scale, y = region.y + Math.floor(i / 4 / p.width) / scale;
            const button = list.find((b) => x >= b.x - 1 && x < b.x + b.width + 1);
            where.add(`${button ? button.name : "outside"} y-top=${(y - (button ?? list[0]).y).toFixed(1)}`);
          }
          return { count, max, where: [...where].slice(0, 8) };
        }, [a, b, clip, dpr, boxes]);
        console.log(`dpr ${dpr} zoom ${zoom}: button height ${boxes[0].height.toFixed(2)}, overflow ${boxes[0].overflow}; `
          + `clip vs visible ${JSON.stringify(await diff(images.cut, images.visible))}; `
          + `control hidden vs visible ${JSON.stringify(await diff(images.hidden, images.visible))}`);
        await page.context().close();
      }
    }
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1500)); process.exitCode = 1; });
