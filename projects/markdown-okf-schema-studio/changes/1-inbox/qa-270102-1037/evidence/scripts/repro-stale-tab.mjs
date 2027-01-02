// type in a block editor, switch to another tab without Done, come back
export default async ({ page, studio, open, sleep }) => {
  await open("close3.md"); await sleep(1500); let f = await studio(); const em = f.getByRole("button", { name: /edit mode/ }).first(); if ((await em.getAttribute("aria-pressed")) !== "true") await em.click(); await sleep(700);
  await f.getByText("Bravo paragraph.").click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" TYPED"); await sleep(1000);
  await page.locator(".tabs-container .tab", { hasText: "close2" }).click(); await sleep(2500);
  await page.locator(".tabs-container .tab", { hasText: "close3" }).click(); await sleep(6000);
  f = await studio(); const st = async (l) => console.log(l, JSON.stringify(await f.evaluate(() => ({ text: [...document.querySelectorAll("p")].map(p => p.innerText).filter(t => /Bravo/.test(t)), editor: [...document.querySelectorAll("textarea")].filter(t => t.offsetParent).map(t => t.value) }))), "dirty", /dirty/.test(await page.locator(".tab.active").first().getAttribute("class")));
  await st("6s after return:"); await page.screenshot({ path: process.env.EV + "/39-stale-tab.png", clip: { x: 353, y: 90, width: 1083, height: 300 } });
  await f.getByText("Bravo paragraph.").first().click(); await sleep(1500); await st("clicked the block:");
};
