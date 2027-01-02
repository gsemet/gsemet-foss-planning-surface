import { drag, diff } from "./lib.mjs";
export default async ({ page, studio, openStudio, closeAll, read, save, sleep, edit, shot, ws }) => {
  await closeAll(); await openStudio("lists.md"); let f = await studio(); await edit(f);
  const orig = read("lists.md");
  const h = () => f.locator(".okf-list-editor-handle");
  console.log("handles", await h().count());
  const li = (t) => f.locator(`xpath=//li[starts-with(normalize-space(.), "${t}")]`).first();
  // handle index by the height of the item it belongs to
  const handleOf = async (t) => { const b = await li(t).boundingBox(); const all = await h().all(); let best, d = 1e9; for (const x of all) { const q = await x.boundingBox(); const dd = Math.abs(q.y + q.height / 2 - (b.y + 12)); if (dd < d) { d = dd; best = x; } } return best; };
  const run = async (label, from, to, fy, mid) => {
    await drag(page, await handleOf(from), li(to), 0.3, fy, mid); await save(); console.log(label, "|", diff(orig, read("lists.md")));
    await page.keyboard.press("Control+z"); await sleep(1500); await save();
    console.log("   after one undo:", diff(orig, read("lists.md"))); f = await studio();
  };
  await run("first(+child) -> below third", "first", "third", 0.85, () => shot("list-drag-mid.png", ws + "/.."));
  await run("third -> above first", "third", "first", 0.1);
  await run("child -> under second (other level)", "child of first", "second", 0.7);
  await run("ordered 'five' -> above 'three'", "five", "three", 0.2);
  await run("task two -> above task one", "task two", "task one", 0.2);
  await run("first -> other list", "first", "other list b", 0.7);
  await run("other b -> above other a", "other list b", "other list a", 0.2);
};
