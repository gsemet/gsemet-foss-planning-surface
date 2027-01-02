// usage: ... syncset.mjs <label> : side preview with the scroll settings as the user settings file has them
export default async ({ page, studio, openText, command, sleep, args }) => {
  await command("View: Close All Editors"); await sleep(1000); await openText("nava.md"); await command("Markdown OKF-Schema Studio: Open Preview to Side"); await sleep(3500);
  let f = await studio();
  if (!(await f.locator("button[data-anchor-mode]").isVisible())) await f.getByRole("button", { name: "Show view controls" }).click();
  const editorTop = async () => Math.min(...(await page.locator(".part.editor .monaco-editor .line-numbers").evaluateAll((els) => els.filter((e) => e.getBoundingClientRect().top >= e.closest(".monaco-editor").getBoundingClientRect().top - 2).map((e) => Number(e.textContent)))));
  const pv = () => f.evaluate(() => Number([...document.querySelectorAll("[data-line]")].find((x) => x.getBoundingClientRect().top >= 0 && x.getBoundingClientRect().height > 0).getAttribute("data-line")) + 1);
  const state = async (l) => { await sleep(1500); console.log(args[0], l.padEnd(28), "editor", await editorTop(), "preview", await pv(), "anchor", await f.locator("button[data-anchor-mode]").getAttribute("data-anchor-mode")); };
  const wheel = async (side, dy) => { const loc = side === "editor" ? page.locator(".part.editor .monaco-editor .editor-scrollable").first() : page.locator("iframe.webview:visible").last(); const b = await loc.boundingBox(); await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); for (let i = 0; i < 6; i++) { await page.mouse.wheel(0, dy / 6); await sleep(120); } };
  await state("start"); await wheel("editor", 1200); await state("wheel editor"); await wheel("preview", 1200); await state("wheel preview");
  if (args[0] === "default") {
    // type above the reading position while the preview is scrolled
    await page.locator(".part.editor .monaco-editor .view-line").nth(3).click(); await page.keyboard.press("End"); await page.keyboard.type(" typed", { delay: 60 }); await sleep(2000); await state("after typing in editor");
    for (let i = 0; i < 6; i++) await page.keyboard.press("Control+z"); await sleep(1500);
  }
};
