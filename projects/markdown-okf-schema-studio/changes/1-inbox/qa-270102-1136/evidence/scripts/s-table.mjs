// spreadsheet cells pasted into a table cell, one undo
import { clip, disk, edit, state, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c;
  let f = await edit(c, "table.md");
  await f.locator("td", { hasText: /^\s*one\s*$/ }).first().click(); await sleep(900); await page.keyboard.press("Control+a");
  clip(ws, "text", 'alpha\tBo|b\tx\r\nbeta\t"two\nlines"\ty\r\ngamma\t**c**\t\r\n');
  await page.keyboard.press("Control+v"); await sleep(3000); await page.keyboard.press("Control+s"); await sleep(1500); say("after paste", disk(ws, "table.md"));
  await page.screenshot({ path: ws + "/../full.png" });
  await page.keyboard.press("Escape"); await sleep(1000); say("focus/state", await state(await studio()));
  await page.keyboard.press("Control+z"); await sleep(2000); await page.keyboard.press("Control+s"); await sleep(1500); say("after one Ctrl+Z", disk(ws, "table.md"));
  await page.keyboard.press("Control+y"); await sleep(2000); await page.keyboard.press("Control+s"); await sleep(1500); say("after Ctrl+Y", disk(ws, "table.md"));
};
