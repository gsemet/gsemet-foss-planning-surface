// three block edits, undo/redo from the page, inside a text box, move block, checkbox, front matter field
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; let f = await edit(c, "history.md"); const start = disk(ws, "history.md");
  const body = () => disk(ws, "history.md").replace(/\r/g, "").split("\n").filter(Boolean).slice(3).join(" | ");
  const save = async (l) => { await sleep(1800); await page.keyboard.press("Control+s"); await sleep(1500); say(l, body()); };
  for (const n of ["First", "Second", "Third"]) { f = await studio(); await f.getByText(n + " history line.").click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" " + n.toUpperCase()); await page.keyboard.press("Control+Enter"); await sleep(1800); }
  await save("three edits");
  for (let i = 1; i <= 3; i++) { await page.keyboard.press("Control+z"); await save("undo " + i); }
  say("back to start", disk(ws, "history.md") === start);
  await page.keyboard.press("Control+z"); await save("undo with nothing left");
  await page.keyboard.press("Control+y"); await save("redo Ctrl+Y"); await page.keyboard.press("Control+Shift+z"); await save("redo Ctrl+Shift+Z"); await page.keyboard.press("Control+Shift+Z"); await save("redo Ctrl+Shift+Z (caps)");
  f = await studio(); await f.getByText("Second history line. SECOND").click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" aaa"); await sleep(2000); await page.keyboard.type(" bbb"); await sleep(2000);
  const ta = async (l) => say(l, (await state(await studio())).ta);
  await ta("typed in box"); for (let i = 0; i < 2; i++) await page.keyboard.press("Control+z"); await sleep(600); await ta("box undo x2"); await page.keyboard.press("Control+y"); await sleep(600); await ta("box redo");
  await page.keyboard.press("Control+Alt+ArrowUp"); await sleep(2500); await save("block moved up"); await ta("editor after move");
  await page.keyboard.press("Escape"); await sleep(900); await page.keyboard.press("Control+z"); await save("undo after move");
  f = await studio(); await f.locator("input[type=checkbox]").first().click(); await save("checkbox"); await page.keyboard.press("Control+z"); await save("undo checkbox"); say("box checked in page", await (await studio()).locator("input[type=checkbox]").first().isChecked());
  f = await studio(); await f.locator("td", { hasText: /^\s*History\s*$/ }).first().click(); await sleep(900); await page.keyboard.press("Control+a"); await page.keyboard.type("Changed title"); await page.keyboard.press("Control+z"); await sleep(600); await ta("field after Ctrl+Z"); say("  document body", body()); await page.keyboard.press("Escape"); await sleep(800);
  await page.screenshot({ path: ws + "/../full.png" });
};
