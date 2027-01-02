// real mouse drag (CDP input) from one locator to a point in another
export async function drag(page, from, to, fx = 0.5, fy = 0.75, mid) {
  const a = await from.boundingBox(), b = await to.boundingBox();
  await page.mouse.move(a.x + a.width / 2, a.y + a.height / 2); await page.mouse.down();
  await page.mouse.move(a.x + a.width / 2 + 5, a.y + a.height / 2 + 5, { steps: 3 });
  await page.mouse.move(b.x + b.width * fx, b.y + b.height * fy, { steps: 12 });
  await page.waitForTimeout(250);
  if (mid) await mid();
  await page.mouse.up(); await page.waitForTimeout(1200);
}
export function diff(a, b) {
  const x = a.split(/\r?\n/), y = b.split(/\r?\n/); let s = 0; while (s < x.length && s < y.length && x[s] === y[s]) s++;
  let e = 0; while (e < x.length - s && e < y.length - s && x[x.length - 1 - e] === y[y.length - 1 - e]) e++;
  return a === b ? "unchanged" : `L${s + 1} - ${JSON.stringify(x.slice(s, x.length - e))} + ${JSON.stringify(y.slice(s, y.length - e))}`;
}
