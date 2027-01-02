// rich text with a heading and a list pasted with the caret at the end of a paragraph
import { clip, disk, edit, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws } = c; const f = await edit(c, "paste.md");
  await f.getByText("Alpha paragraph.").click(); await sleep(900); await page.keyboard.press("End");
  clip(ws, "html", "<h2>Head</h2><ul><li>one</li><li>two</li></ul>"); await page.keyboard.press("Control+v"); await sleep(3000);
  await page.keyboard.press("Control+Enter"); await sleep(1500); await page.keyboard.press("Control+s"); await sleep(1500); say("disk", disk(ws, "paste.md"));
};
