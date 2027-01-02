import { drag, diff } from "./lib.mjs";
export default async ({ page, studio, openStudio, closeAll, read, save, sleep, edit, shot, ws }) => {
  await closeAll(); await openStudio("props.md"); let f = await studio(); await edit(f);
  const orig = read("props.md");
  console.log("handles on the closed table:", await f.locator("[class*=handle], [draggable=true]").count());
  const openTags = async () => { await f.getByText("bravo").first().click(); await sleep(1200); };
  const h = () => f.locator(".okf-list-editor-handle");
  const values = () => f.evaluate(() => [...document.querySelectorAll("input[aria-label^='List item']")].map((i) => i.value));
  const run = async (label, from, to, fy, mid) => {
    await openTags(); console.log(label, "| handles", await h().count(), "before", await values());
    await drag(page, h().nth(from), f.getByRole("textbox", { name: `List item ${to + 1}` }), 0.3, fy, mid);
    console.log("   editor after drop", await values(), "| file:", diff(orig, read("props.md")));
    await f.getByRole("heading", { name: "Properties" }).last().click(); await sleep(1500); await save();
    console.log("   after leaving:", diff(orig, read("props.md")));
    await page.keyboard.press("Control+z"); await sleep(1500); await save(); console.log("   after one undo:", diff(orig, read("props.md"))); f = await studio();
  };
  await run("item1 -> below item3", 0, 2, 0.85, () => shot("prop-drag-mid.png", ws + "/.."));
  await run("item3 -> above item1", 2, 0, 0.1);
  await openTags(); await drag(page, h().nth(0), f.getByText("Body."), 0.3, 0.5); console.log("drop outside editor:", await values(), diff(orig, read("props.md")));
};
