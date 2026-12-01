// CR-532 step 2: can headless Chromium be made to animate a wheel or key scroll? Per-frame scrollY samples prove it.
// Run from the CR worktree after `npm run compile`: node --import ./scripts/register-myst-patches.mjs <this file>
const { chromium } = require(process.cwd() + "/node_modules/playwright-core");
const { buildPage, openPage } = require(process.cwd() + "/out/test/page/chromiumPage.js");
const MARKDOWN = `# Title\n\n${Array.from({ length: 150 }, (_, index) => `Paragraph ${index + 1} of the document.`).join("\n\n")}\n`;

const sample = (page, frames) => page.evaluate(async (frames) => {
  const samples = [];
  const started = performance.now();
  await new Promise((resolve) => {
    const tick = () => { samples.push([Math.round(performance.now() - started), Math.round(window.scrollY * 10) / 10]); if (samples.length >= frames) resolve(); else requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  });
  return samples;
}, frames);

async function trial(name, launchOptions, input) {
  let browser;
  try {
    browser = await chromium.launch(launchOptions);
    const page = await openPage(browser, await buildPage(MARKDOWN));
    await page.mouse.move(400, 300);
    await page.evaluate(() => window.scrollTo({ top: 300, behavior: "instant" }));
    await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
    const sampling = sample(page, 90);
    await new Promise((r) => setTimeout(r, 50));
    await input(page);
    const samples = await sampling;
    const values = [...new Set(samples.map((s) => s[1]))];
    console.log(`${name}: ${values.length} distinct scrollY over 90 frames -> ${values.join(", ")}`);
  } catch (error) {
    console.log(`${name}: ERROR ${String(error.message).split("\n")[0]}`);
  } finally { await browser?.close(); }
}

const wheel = (page) => page.mouse.wheel(0, 300);
const down = (page) => page.keyboard.press("PageDown");
const variants = [
  ["--enable-smooth-scrolling", { args: ["--enable-smooth-scrolling"] }],
  ["--enable-features=SmoothScrolling", { args: ["--enable-features=SmoothScrolling"] }],
  ["--enable-smooth-scrolling + ignore --disable-field-trial-config", { args: ["--enable-smooth-scrolling"], ignoreDefaultArgs: ["--disable-field-trial-config"] }],
  ["channel chromium (new headless) + --enable-smooth-scrolling", { channel: "chromium", args: ["--enable-smooth-scrolling"] }],
  ["headed + --enable-smooth-scrolling", { headless: false, args: ["--enable-smooth-scrolling"] }],
];
(async () => {
  for (const [name, options] of variants) {
    await trial(`${name}, wheel 300`, options, wheel);
    await trial(`${name}, PageDown`, options, down);
  }
})().catch((error) => { console.error(error); process.exit(1); });
