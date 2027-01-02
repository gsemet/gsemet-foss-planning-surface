import { drag, diff } from "./lib.mjs";
export default async ({ page, studio, openText, command, read, save, sleep, edit }) => {
  await command("View: Close All Editors"); await sleep(1000); await openText("tables.md"); await command("Markdown OKF-Schema Studio: Open in Studio at This Line"); await sleep(3000);
  let f = await studio(); await edit(f); const orig = read("tables.md");
  const undo = async () => { await page.keyboard.press("Escape"); await sleep(800); await page.keyboard.press("Control+z"); await sleep(1500); await save(); console.log("   after undo:", diff(orig, read("tables.md"))); };
  // S7: cell editor of the same table open, typed text, drag its row
  await f.locator("table").first().locator("tbody tr").nth(1).locator("td").first().click(); await sleep(1500);
  await page.keyboard.press("Control+End"); await page.keyboard.type("X");
  await drag(page, f.locator(".okf-table-row-handle").nth(1), f.locator("table").first().locator("tbody tr").nth(3), 0.3, 0.85);
  await save(); console.log("row drag with cell editor open |", diff(orig, read("tables.md"))); await undo();
  // S6: block editor open elsewhere, drag is cancelled
  f = await studio(); await f.getByText("Middle paragraph.").click(); await sleep(1500);
  const n = async () => f.locator("textarea").count();
  console.log("editors open before drag:", await n()); await drag(page, f.locator(".okf-table-row-handle").first(), f.locator("table").first().locator("tbody tr").nth(2), 0.3, 0.85, async () => console.log("editors open during drag:", await n()));
  await save(); console.log("row drag with block editor open |", diff(orig, read("tables.md")));
};
