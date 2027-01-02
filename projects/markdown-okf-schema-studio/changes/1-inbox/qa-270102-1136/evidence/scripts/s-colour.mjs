// colour swatch, hex, background, remove on a selected word
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; let f = await edit(c, "cite.md");
  await f.getByText("Some claim here.").first().click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" red word"); for (let i = 0; i < 4; i++) await page.keyboard.press("Shift+ArrowLeft");
  const ta = async (l) => say(l, (await state(f)).ta);
  const colour = () => f.getByRole("button", { name: "Colour", exact: true }).click().then(() => sleep(600));
  const dlg = f.locator('[role=menu][aria-label="Colour"]');
  const hex = () => dlg.locator("input");
  await colour(); say("popover buttons", await dlg.locator("button").evaluateAll(b => b.map(x => x.getAttribute("aria-label") || x.innerText)));
  await dlg.locator(".sphinx-preview-edit-color-grid button").nth(0).click(); await sleep(600); await ta("first swatch");
  await colour(); await hex().fill("#abc"); await hex().press("Enter"); await sleep(600); await ta("hex #abc on the selection");
  await colour(); await hex().fill("red;x"); await hex().press("Enter"); await sleep(600); await ta("bad hex"); say("popover open", await dlg.count()); await page.keyboard.press("Escape"); await sleep(400);
  await colour(); await dlg.getByRole("button", { name: "Background" }).click(); await hex().fill("#00ff00"); await hex().press("Enter"); await sleep(600); await ta("background hex");
  await colour(); await dlg.getByRole("button", { name: "Remove" }).click(); await sleep(600); await ta("remove");
  await page.keyboard.press("Control+Enter"); await sleep(1500); await page.keyboard.press("Control+s"); await sleep(1200); say("disk", disk(ws, "cite.md"));
};
