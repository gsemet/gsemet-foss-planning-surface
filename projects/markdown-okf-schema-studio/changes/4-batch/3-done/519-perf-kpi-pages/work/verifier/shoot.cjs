// node shoot.cjs <worktree> <html file> <out png> <width> <mode: page|header>
const path = require("node:path");
const fs = require("node:fs");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [worktree, file, out, width, mode] = process.argv.slice(2);
const { chromium } = createRequire(path.join(worktree, "package.json"))("playwright-core");

(async () => {
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: Number(width), height: 480 } });
    await page.goto(pathToFileURL(path.resolve(file)).href);
    await page.evaluate(() => document.fonts.ready);
    const facts = await page.evaluate(() => {
      const box = document.querySelector(".table-scroll");
      const marked = document.querySelector('[data-met="false"]');
      const plain = [...document.querySelectorAll(".perf-table td:last-child")].find((cell) => !cell.dataset.met);
      const number = document.querySelector(".perf-table td.number");
      return {
        headerLinks: [...document.querySelectorAll("nav.site a")].map((a) => a.textContent.trim()),
        pageScrollsSideways: document.documentElement.scrollWidth > document.documentElement.clientWidth,
        brokenImages: [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).length,
        tableBox: box && { width: box.clientWidth, content: box.scrollWidth },
        markedColor: marked && getComputedStyle(marked).color,
        markedText: marked && marked.textContent,
        plainColor: plain && getComputedStyle(plain).color,
        numberAlign: number && getComputedStyle(number).textAlign,
        refToken: getComputedStyle(document.documentElement).getPropertyValue("--ref").trim(),
      };
    });
    console.log(path.basename(out), width, JSON.stringify(facts));
    if (mode === "header") await page.locator("header.top").screenshot({ path: out });
    else await page.screenshot({ path: out, fullPage: true });
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
