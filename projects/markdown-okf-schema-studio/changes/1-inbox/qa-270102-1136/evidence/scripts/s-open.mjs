export default async ({ page, studio, open, sleep, shot, ws }) => {
  await sleep(2000); await open(process.env.F || "paste.md"); const f = await studio();
  console.log((await f.evaluate(() => [...document.querySelectorAll("button")].filter(b => b.offsetParent).map(b => b.getAttribute("aria-label") || b.innerText))).join(" | "));
  await page.screenshot({ path: ws + "/../full.png" });
};
