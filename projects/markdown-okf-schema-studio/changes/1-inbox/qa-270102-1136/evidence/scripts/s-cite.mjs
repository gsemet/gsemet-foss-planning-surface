// Citation button: list, filter, pick, Escape; second citation
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; let f = await edit(c, "cite.md");
  await f.getByText("Some claim here.").first().click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" See ");
  const pal = async () => say("palette mode", await f.evaluate(() => document.querySelector("select")?.value));
  await pal(); await f.locator("select").first().selectOption("myst"); await sleep(700); await pal();
  const btn = f.getByRole("button", { name: /Citation/ }).first();
  const open = async () => { await btn.click(); await sleep(1500); };
  const list = () => f.evaluate(() => [...document.querySelectorAll('[role=menu],[role=listbox],[role=dialog]')].filter(e => e.getBoundingClientRect().height).map(e => e.innerText.replace(/\n/g, " ")));
  await open(); say("list", await list()); await page.screenshot({ path: ws + "/../full.png" });
  await page.keyboard.type("lamport"); await sleep(500); say("filter", await list()); await page.keyboard.press("Enter"); await sleep(800); say("inserted", (await state(f)).ta);
  await open(); await page.keyboard.press("Escape"); await sleep(500); say("escape", (await state(f)).ta); say("focus", await f.evaluate(() => document.activeElement.tagName));
  await page.keyboard.press("End"); await open(); await page.keyboard.type("texbook"); await sleep(500); say("filter by title", await list()); await page.keyboard.press("Enter"); await sleep(800); say("second", (await state(f)).ta);
  await page.keyboard.press("Control+z"); await sleep(500); say("undo", (await state(f)).ta);
  await page.keyboard.press("Control+Enter"); await sleep(1500); await page.keyboard.press("Control+s"); await sleep(1200); say("disk", disk(ws, "cite.md")); await page.screenshot({ path: ws + "/../full.png" });
};
