// Probe: does Chromium coalesce two typing chunks 600 ms apart into one undo step in a textarea?
const { chromium } = require(process.argv[2] + "/node_modules/playwright-core");
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent('<textarea id=t>owner: Ada\n</textarea>');
  await page.focus("#t");
  await page.keyboard.press("Control+End");
  const v = () => page.evaluate(() => document.getElementById("t").value);
  await page.keyboard.type(" abc", { delay: 25 });
  await new Promise(r => setTimeout(r, 600));
  await page.keyboard.type(" def", { delay: 25 });
  await new Promise(r => setTimeout(r, 600));
  console.log("typed", JSON.stringify(await v()));
  await page.evaluate(() => document.execCommand("undo"));
  console.log("undo1", JSON.stringify(await v()));
  await page.evaluate(() => document.execCommand("undo"));
  console.log("undo2", JSON.stringify(await v()));
  // with a caret move between chunks
  await page.evaluate(() => { const t = document.getElementById("t"); t.value = "owner: Ada\n"; });
  await browser.close();
})().catch(e => { console.error("PROBE ERROR", e.message); process.exit(1); });
