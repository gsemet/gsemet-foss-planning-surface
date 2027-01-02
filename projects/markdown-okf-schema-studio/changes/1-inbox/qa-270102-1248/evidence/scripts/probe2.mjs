export default async ({ studio, page, ws }) => {
  const f = await studio();
  console.log(await f.evaluate(() => JSON.stringify([...document.querySelectorAll("button")].slice(0, 25).map((b) => [b.getAttribute("aria-label"), b.title, b.getAttribute("aria-pressed"), b.disabled]))));
  await page.screenshot({ path: ws + "/../win.png" });
};
