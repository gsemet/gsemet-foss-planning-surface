// figure form: refusals, Browse, Apply, Ctrl+Z/Y; Figure button on a plain paragraph and Escape
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; let f = await edit(c, "fig.md");
  await f.locator("figure").first().hover(); await sleep(800); await f.getByRole("button", { name: /Edit figure/ }).click(); await sleep(1500);
  const q = page.locator(".quick-input-widget");
  const lab = (n) => f.getByLabel(n, { exact: true });
  const errs = () => f.evaluate(() => [...document.querySelectorAll("[aria-invalid=true]")].map(e => e.value).concat([...document.querySelectorAll("[role=alert],[role=status]")].map(e => e.innerText).filter(Boolean)));
  await lab("Width").fill("abc"); await f.getByRole("button", { name: "Apply" }).click(); await sleep(700); say("width abc", await errs());
  await lab("Width").fill("40%"); await lab("Align").selectOption("right"); await lab("Name").fill("fig new"); await f.getByRole("button", { name: "Apply" }).click(); await sleep(700); say("name with space", await errs()); say("form open", await lab("Width").count()); await page.keyboard.press("Control+Enter"); await sleep(1500); await page.keyboard.press("Control+s"); await sleep(1500); say("disk after first apply", disk(ws, "fig.md"));
  await f.locator("figure").first().hover(); await sleep(800); await f.getByRole("button", { name: /Edit figure/ }).click(); await sleep(1500);
  await lab("Name").fill("fig-new");
  await f.getByRole("button", { name: /Browse/ }).click(); await sleep(1500); const i = q.locator("input"); await i.fill(ws.replace(/\//g, "\\") + "\\assets\\my green.png"); await sleep(900); await i.press("Enter"); await sleep(1500); say("source after Browse", await lab("Source").inputValue());
  await lab("Caption").fill("New caption with *stars*\nsecond line"); await lab("Alt text").fill("Green: square"); await lab("Legend").fill("New legend.\n\n:::\nfence inside");
  await f.getByRole("button", { name: "Apply" }).click(); await sleep(1500); say("after apply", await errs()); say("text box", (await state(f)).ta);
  await page.keyboard.press("Control+Enter"); await sleep(1500); await page.keyboard.press("Control+s"); await sleep(1200); say("disk", disk(ws, "fig.md"));
  await page.screenshot({ path: ws + "/../full.png" });
  await page.keyboard.press("Control+z"); await sleep(2000); say("undo: dirty text", (await (await studio()).evaluate(() => document.querySelector("figure")?.innerText)));
  await page.keyboard.press("Control+y"); await sleep(2000); say("redo", (await (await studio()).evaluate(() => document.querySelector("figure")?.innerText)));
  f = await studio(); await f.getByText("Plain paragraph here.").click(); await sleep(900); await page.keyboard.press("End");
  await page.keyboard.press("Control+Shift+m"); await sleep(500); await page.keyboard.press("ArrowDown"); await page.keyboard.press("Enter"); await sleep(700);
  await f.getByRole("button", { name: "Figure", exact: true }).click(); await sleep(1500); say("dialog", await q.isVisible()); await i.fill(ws.replace(/\//g, "\\") + "\\assets\\blue.png"); await sleep(900); await i.press("Enter"); await sleep(2000);
  say("focused field", await f.evaluate(() => document.activeElement.closest("label")?.innerText || document.activeElement.getAttribute("aria-label") || document.activeElement.tagName + " " + document.activeElement.id));
  await page.keyboard.press("Escape"); await sleep(800); say("after Escape", (await state(f)).ta);
  await page.keyboard.press("Control+Enter"); await sleep(1500); await page.keyboard.press("Control+s"); await sleep(1200); say("disk", disk(ws, "fig.md"));
};
