import { drag, diff } from "./lib.mjs";
export default async ({ page, studio, read, save, sleep, edit, shot, ws }) => {
  let f = await studio(); await edit(f);
  const orig = read("tables.md");
  const T = (i) => f.locator("table").nth(i);
  const rowH = () => f.locator(".okf-table-row-handle"), colH = () => f.locator(".okf-table-col-handle");
  const run = async (label, fn) => {
    await fn(); await save(); console.log(label, "|", diff(orig, read("tables.md")));
    await page.keyboard.press("Control+z"); await sleep(1500); await save();
    console.log("   after one undo:", diff(orig, read("tables.md"))); f = await studio();
  };
  const row = (t, n) => T(t).locator("tbody tr").nth(n);
  await run("pipe row1 -> below row3", () => drag(page, rowH().nth(0), row(0, 2), 0.3, 0.8, () => shot("row-drag-mid.png", ws + "/..")));
  await run("pipe row4 -> above row1", () => drag(page, rowH().nth(3), row(0, 0), 0.3, 0.2));
  await run("pipe row drop on header", () => drag(page, rowH().nth(1), T(0).locator("thead tr"), 0.3, 0.5));
  await run("pipe row drop on paragraph outside", () => drag(page, rowH().nth(1), f.getByText("Middle paragraph."), 0.3, 0.5));
  await run("pipe col1 -> right of col3", () => drag(page, colH().nth(0), row(0, 1).locator("td").nth(2), 0.8, 0.5, () => shot("col-drag-mid.png", ws + "/..")));
  await run("pipe col3 -> left of col1", () => drag(page, colH().nth(2), row(0, 1).locator("td").nth(0), 0.2, 0.5));
  await run("list-table row1 -> below row3", () => drag(page, rowH().nth(4), row(1, 2), 0.3, 0.8));
  await run("list-table col1 -> right of col3", () => drag(page, colH().nth(3), row(1, 1).locator("td").nth(2), 0.8, 0.5));
  await run("alert row1 -> row2", () => drag(page, rowH().nth(7), row(2, 1), 0.3, 0.8));
  await run("alert col2 -> col1", () => drag(page, colH().nth(7), row(2, 0).locator("td").nth(0), 0.2, 0.5));
  await run("pipe row dropped in another table", () => drag(page, rowH().nth(0), row(2, 1), 0.3, 0.8));
};
