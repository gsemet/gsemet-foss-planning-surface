// CR-532 step 2, facts only: does headless Chromium animate a wheel or key scroll, and is the scroll bar shown and pressable?
// Run from the CR worktree after `npm run compile`: node <this file>. It loads the real preview page through the test helper.
const { chromium } = require(process.cwd() + "/node_modules/playwright-core");
const { buildPage, openPage } = require(process.cwd() + "/out/test/page/chromiumPage.js");
const MARKDOWN = `# Title\n\n${Array.from({ length: 150 }, (_, index) => `Paragraph ${index + 1} of the document.`).join("\n\n")}\n`;

// Samples window.scrollY on every animation frame until `frames` frames passed, around an action started in the page's clock.
const sample = (page, action, frames) => page.evaluate(async ([frames]) => {
  const samples = [];
  const started = performance.now();
  await new Promise((resolve) => {
    const tick = () => { samples.push([Math.round(performance.now() - started), Math.round(window.scrollY * 10) / 10]); if (samples.length >= frames) resolve(); else requestAnimationFrame(tick); };
    requestAnimationFrame(tick);
  });
  return samples;
}, [frames]);

async function scrollFacts(name, launchOptions, input) {
  const browser = await chromium.launch(launchOptions);
  const page = await openPage(browser, await buildPage(MARKDOWN));
  await page.mouse.move(400, 300);
  await page.evaluate(() => window.scrollTo({ top: 300, behavior: "instant" }));
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  const sampling = sample(page, null, 60);
  await new Promise((r) => setTimeout(r, 50));
  await input(page);
  const samples = await sampling;
  const values = [...new Set(samples.map((s) => s[1]))];
  console.log(`${name}: distinct scrollY values over 60 frames: ${values.length} -> ${values.join(", ")}`);
  console.log(`  smooth scrolling pref in page: matchMedia reduce=${await page.evaluate(() => matchMedia("(prefers-reduced-motion: reduce)").matches)}`);
  await browser.close();
}

async function scrollBarFacts(name, launchOptions) {
  const browser = await chromium.launch(launchOptions);
  const page = await openPage(browser, await buildPage(MARKDOWN));
  await page.evaluate(() => {
    window.__ev = [];
    for (const type of ["pointerdown", "mousedown", "pointerup", "mouseup"]) window.addEventListener(type, (e) => window.__ev.push(`${type}@${e.clientX},${e.clientY} target=${e.target.tagName}`), { capture: true });
  });
  const width = await page.evaluate(() => ({ inner: window.innerWidth, client: document.documentElement.clientWidth }));
  const bar = width.inner - width.client;
  console.log(`${name}: window.innerWidth=${width.inner} documentElement.clientWidth=${width.client} -> scroll bar width ${bar}px`);
  if (bar > 0) {
    const x = width.client + bar / 2;
    await page.mouse.move(x, 300);
    await page.mouse.down();
    await page.mouse.up();
    console.log(`  press at (${x},300) on the bar: events=${JSON.stringify(await page.evaluate(() => window.__ev))}`);
    console.log(`  scrollY after the press: ${await page.evaluate(() => window.scrollY)}`);
  }
  await page.mouse.move(400, 300);
  await page.mouse.down();
  await page.mouse.up();
  console.log(`  press at (400,300) in the content: events=${JSON.stringify(await page.evaluate(() => window.__ev.slice(-4)))}`);
  await browser.close();
}

(async () => {
  const defaults = {};
  const shown = { ignoreDefaultArgs: ["--hide-scrollbars"] };
  await scrollFacts("default launch, wheel 100", defaults, (page) => page.mouse.wheel(0, 100));
  await scrollFacts("default launch, 3 wheels of 100", defaults, async (page) => { for (let i = 0; i < 3; i++) await page.mouse.wheel(0, 100); });
  await scrollFacts("default launch, ArrowDown", defaults, (page) => page.keyboard.press("ArrowDown"));
  await scrollFacts("default launch, PageDown", defaults, (page) => page.keyboard.press("PageDown"));
  await scrollFacts("scroll bars shown, wheel 100", shown, (page) => page.mouse.wheel(0, 100));
  await scrollFacts("scroll bars shown, ArrowDown", shown, (page) => page.keyboard.press("ArrowDown"));
  await scrollBarFacts("default launch", defaults);
  await scrollBarFacts("--hide-scrollbars ignored", shown);
  await scrollBarFacts("headed-like channel chromium (new headless), bars shown", { channel: "chromium", ignoreDefaultArgs: ["--hide-scrollbars"] });
})().catch((error) => { console.error(error); process.exit(1); });
