// Probe: a caret move (ArrowLeft, ArrowRight) between two typing chunks splits the undo steps.
const { chromium } = require(process.argv[2] + "/node_modules/playwright-core");
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent('<textarea id=t>owner: Ada\n</textarea>');
  await page.focus("#t");
  await page.keyboard.press("Control+End");
  const v = () => page.evaluate(() => document.getElementById("t").value);
  await page.keyboard.type(" abc", { delay: 25 });
  await page.keyboard.press("ArrowLeft"); await page.keyboard.press("ArrowRight");
  await page.keyboard.type(" def", { delay: 25 });
  console.log("typed", JSON.stringify(await v()));
  for (const n of [1, 2, 3]) { await page.evaluate(() => document.execCommand("undo")); console.log("undo" + n, JSON.stringify(await v())); }
  await page.evaluate(() => document.execCommand("redo")); console.log("redo", JSON.stringify(await v()));
  await browser.close();
})().catch(e => { console.error("PROBE ERROR", e.message); process.exit(1); });
