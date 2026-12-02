// CR-532 step 2: how long does Chromium's smooth scroll last (key scrolls; a CDP wheel is not animated)?
// Samples (ms since the key press, scrollY) per frame with --enable-smooth-scrolling. Run like step2-smooth.cjs.
const { chromium } = require(process.cwd() + "/node_modules/playwright-core");
const { buildPage, openPage } = require(process.cwd() + "/out/test/page/chromiumPage.js");
const MARKDOWN = `# Title\n\n${Array.from({ length: 150 }, (_, index) => `Paragraph ${index + 1} of the document.`).join("\n\n")}\n`;
(async () => {
  const browser = await chromium.launch({ args: ["--enable-smooth-scrolling"] });
  const pagePath = await buildPage(MARKDOWN);
  for (const [key, from] of [["ArrowDown", 300], ["PageDown", 300], ["End", 300], ["Space", 300], ["PageDown", 4000]]) {
    const page = await openPage(browser, pagePath);
    await page.mouse.move(400, 300);
    await page.evaluate((y) => window.scrollTo({ top: y, behavior: "instant" }), from);
    await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
    await page.evaluate(() => { window.__s = []; window.__t0 = undefined; const tick = () => { if (window.__t0 !== undefined) window.__s.push([Math.round(performance.now() - window.__t0), Math.round(window.scrollY)]); requestAnimationFrame(tick); }; requestAnimationFrame(tick);
      window.addEventListener("keydown", () => { window.__t0 = performance.now(); }, { capture: true }); });
    await page.keyboard.press(key);
    await new Promise((r) => setTimeout(r, 1500));
    const s = await page.evaluate(() => window.__s);
    const end = s[s.length - 1][1];
    const first = s.find(([, y]) => y !== from);
    const settled = s.find(([, y]) => y === end);
    console.log(`${key} from ${from}: first move at ${first && first[0]} ms, reaches its end ${end} at ${settled[0]} ms, ${new Set(s.map((x) => x[1])).size} distinct values`);
    console.log("  " + s.filter(([, y], i) => i === 0 || y !== s[i - 1][1]).map(([t, y]) => `${t}ms:${y}`).join(" "));
    await page.close();
  }
  await browser.close();
})().catch((error) => { console.error(error); process.exit(1); });
