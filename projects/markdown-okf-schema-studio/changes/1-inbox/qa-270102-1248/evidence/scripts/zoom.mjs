import { drag, diff } from "./lib.mjs";
export default async ({ page, studio, openStudio, closeAll, read, save, sleep, edit, shot, ws }) => {
  await closeAll(); await openStudio("zoom.md"); let f = await studio();
  if (!(await f.getByRole("button", { name: "Zoom in" }).isVisible())) await f.getByRole("button", { name: "Show view controls" }).click();
  const state = () => f.evaluate(() => {
    const z = (document.documentElement.getAttribute("data-sphinx-preview-zoom") ?? document.body.getAttribute("data-sphinx-preview-zoom"));
    const w = (s) => { const e = document.querySelector(s); return e ? Math.round(e.getBoundingClientRect().width) + "x" + Math.round(e.getBoundingClientRect().height) : null; };
    return { z, p: getComputedStyle(document.querySelector("p")).fontSize, mermaid: w(".mermaid svg"), katex: w(".katex"), table: w("table"),
      titles: [...document.querySelectorAll("button")].filter((b) => /Zoom/.test(b.getAttribute("aria-label"))).map((b) => b.title + (b.disabled ? " [disabled]" : "")) };
  });
  const press = async (n, times) => { for (let i = 0; i < times; i++) { const b = f.getByRole("button", { name: n }); if (await b.isDisabled()) break; await b.click(); await sleep(250); } await sleep(1500); };
  console.log("100", JSON.stringify(await state()));
  await press("Zoom out", 8); console.log("min", JSON.stringify(await state())); await shot("zoom-min.png", ws + "/..");
  await press("Zoom in", 25); console.log("max", JSON.stringify(await state())); await shot("zoom-max.png", ws + "/..");
  await edit(f); const orig = read("zoom.md");
  const geo = () => f.evaluate(() => { const r = (e) => { const b = e.getBoundingClientRect(); return [Math.round(b.left), Math.round(b.top + b.height / 2), Math.round(b.right)]; }; return { rows: [...document.querySelectorAll("tbody tr")].map(r), rowH: [...document.querySelectorAll(".okf-table-row-handle")].map(r), li: [...document.querySelectorAll("li[data-line], ul > li")].slice(0, 2).map(r), liH: [...document.querySelectorAll(".okf-list-editor-handle:not(.okf-table-row-handle):not(.okf-table-col-handle)")].map(r) }; });
  for (const [label, n, t] of [["200", "Zoom in", 0], ["70", "Zoom out", 20]]) {
    await press(n, t); console.log("handles at", label, JSON.stringify(await geo()));
    await drag(page, f.locator(".okf-table-row-handle").first(), f.locator("tbody tr").nth(1), 0.3, 0.8); await save(); console.log("  row drag", diff(orig, read("zoom.md")));
    await page.keyboard.press("Control+z"); await sleep(1500); await save(); f = await studio(); await shot(`zoom-${label}-edit.png`, ws + "/..");
  }
  await edit(f, false);
  await closeAll(); await openStudio("zoom.md"); f = await studio(); console.log("reopened", (await state()).z);
  await openStudio("nava.md"); f = await studio(); console.log("other doc", await f.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-zoom") ?? document.body.getAttribute("data-sphinx-preview-zoom")));
  // reading line kept
  const top = () => f.evaluate(() => { const h = [...document.querySelectorAll("p, h2")].find((e) => e.getBoundingClientRect().top >= 40); return h.textContent.slice(0, 30) + " @" + Math.round(h.getBoundingClientRect().top); });
  await f.evaluate(() => [...document.querySelectorAll("h2")].find((h) => h.textContent.startsWith("Part 20")).scrollIntoView()); await sleep(1500);
  console.log("before zoom", await top()); await press("Zoom in", 6); console.log("after +60", await top()); await press("Zoom out", 6); console.log("back", await top());
  if (!(await f.getByRole("button", { name: "Zoom in" }).isVisible())) console.log("zoom hidden");
  await press("Zoom in", 30); await press("Zoom out", 10); console.log("reset", (await f.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-zoom") ?? document.body.getAttribute("data-sphinx-preview-zoom"))));
};
