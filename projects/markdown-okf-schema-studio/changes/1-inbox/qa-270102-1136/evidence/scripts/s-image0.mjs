// Image button, then Escape in the file dialog: is the editor still open?
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; let f = await edit(c, "cite.md");
  await f.getByText("Second claim.").first().click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" MINE");
  await f.getByRole("button", { name: "Colour", exact: true }).click(); await sleep(1200); say("colour dom", (await f.evaluate(() => [...document.querySelectorAll('[aria-label="Colour"]')].map(e => e.outerHTML.slice(0, 500))))); await page.keyboard.press("Escape"); await sleep(500);
  say("before", await state(f));
  await f.getByRole("button", { name: "Image", exact: true }).click(); await sleep(2500);
  say("dialog open, page", await state(f)); await page.screenshot({ path: ws + "/../full.png" });
  await page.keyboard.press("Escape"); await sleep(3000);
  f = await studio(); say("after cancel", await state(f)); say("disk", disk(ws, "cite.md")); await page.screenshot({ path: ws + "/../full2.png" });
};
