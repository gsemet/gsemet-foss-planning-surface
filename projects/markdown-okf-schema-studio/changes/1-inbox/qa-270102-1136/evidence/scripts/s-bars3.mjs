// bar tooltip (screenshot), Diff button off and on, unsaved block edit gets a bar
import { say, disk } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws } = c; let f = await c.studio();
  const side = f.getByRole("button", { name: "Hide side-by-side changes since last commit" }); if (await side.isVisible()) { await side.click(); await sleep(900); }
  say("unsaved: p shown", await f.locator("p[data-line]").first().innerText());
  const b = await f.locator("p[data-line]").first().boundingBox();
  await page.mouse.move(420, 600); await page.mouse.move(363, b.y + b.height / 2, { steps: 5 }); await sleep(1500); await page.screenshot({ path: ws + "/../full2.png" });
  const diff = f.getByRole("button", { name: /^(Hide|Show) changes since last commit$/ });
  if (!(await diff.isVisible())) await f.getByRole("button", { name: "Show view controls" }).click();
  await diff.click(); await sleep(900); say("Diff off", [await diff.getAttribute("aria-label"), await diff.getAttribute("aria-pressed")]); await page.screenshot({ path: ws + "/../full3.png" });
  await diff.click(); await sleep(900); say("Diff on", [await diff.getAttribute("aria-label"), await diff.getAttribute("aria-pressed")]);
  await f.getByRole("button", { name: "Show side-by-side changes since last commit" }).click(); await sleep(1500); await page.screenshot({ path: ws + "/../full.png" });
};
