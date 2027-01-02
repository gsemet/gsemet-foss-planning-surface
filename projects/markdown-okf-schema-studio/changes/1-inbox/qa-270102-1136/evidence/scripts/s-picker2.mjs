// emoji picker, colour picker, colour code button (text box is already open on cite.md)
import { disk, state, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; const f = await studio();
  const ta = async (l) => say(l, (await state(f)).ta);
  const pop = () => f.evaluate(() => [...document.querySelectorAll('[role=dialog],[role=listbox],[role=grid],[role=menu]')].filter(e => e.getBoundingClientRect().height > 0).map(e => (e.getAttribute("aria-label") || "") + ": " + e.innerText.slice(0, 120).replace(/\n/g, " ")));
  await f.getByRole("button", { name: "Emoji", exact: true }).click(); await sleep(700); say("emoji popover", await pop());
  await page.keyboard.type("rocket"); await sleep(500); say("filtered", await pop()); await page.keyboard.press("Enter"); await sleep(700); await ta("after Enter");
  await f.getByRole("button", { name: "Emoji", exact: true }).click(); await sleep(500); await page.keyboard.type("zzzqq"); await sleep(400); say("no match", await pop()); await page.keyboard.press("Enter"); await page.keyboard.press("Escape"); await sleep(500); await ta("Esc"); say("focus", await f.evaluate(() => document.activeElement.tagName));
  await f.getByRole("button", { name: "Emoji", exact: true }).click(); await sleep(500); await page.keyboard.type("heart"); await sleep(400); await page.keyboard.press("ArrowRight"); await page.keyboard.press("Enter"); await sleep(600); await ta("arrow + Enter");
  await page.keyboard.press("Control+z"); await sleep(400); await ta("undo"); await page.keyboard.press("Control+y"); await sleep(400); await ta("redo");
  await page.keyboard.type(" red word"); for (let i = 0; i < 4; i++) await page.keyboard.press("Shift+ArrowLeft");
  await f.getByRole("button", { name: "Colour", exact: true }).click(); await sleep(700); say("colour popover", await pop()); await page.screenshot({ path: ws + "/../full.png" });
};
