// edits a block in Studio, types in the split text editor far from that block, then presses Done
export default async ({ page, studio, open, command, sleep }) => {
  await command("View: Close All Editors"); await open("pair.md");
  await command("View: Split Editor Right"); await sleep(2500);
  let f = await studio();
  console.log("editors:", await page.locator(".editor-group-container").count(), "monaco:", await page.locator(".editor-instance .monaco-editor").count());
  if ((await f.getByRole("button", { name: /edit mode/ }).getAttribute("aria-pressed")) !== "true") await f.getByRole("button", { name: /edit mode/ }).click(); await sleep(700);
  await f.getByText("Bravo paragraph.").click(); await sleep(1000); await page.keyboard.press("End"); await page.keyboard.type(" MINE");
  await page.locator(".editor-instance .monaco-editor .view-lines").first().click(); await page.keyboard.press("Control+End"); await page.keyboard.type("Typed in the text editor."); await sleep(3000);
  f = await studio();
  const st = () => f.evaluate(() => JSON.stringify({ ta: [...document.querySelectorAll("textarea")].filter(t => t.offsetParent).map(t => t.value), status: [...document.querySelectorAll('[role=status]')].map(e => e.innerText).filter(Boolean) }));
  console.log("after typing in text editor", await st());
  const done = f.getByRole("button", { name: "Done" });
  if (await done.count()) { await done.click(); await sleep(2500); console.log("after Done", await st()); }
  console.log("text editor:", JSON.stringify(await page.locator(".editor-instance .monaco-editor .view-lines").first().innerText()));
  await page.screenshot({ path: process.env.EV + "/17-texteditor.png" });
};
