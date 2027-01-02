export default async ({ studio, openStudio, closeAll, sleep, shot, ws }) => {
  await closeAll(); await openStudio("zoomdiag.md"); let f = await studio(); await sleep(6000);
  if (!(await f.getByRole("button", { name: "Zoom in" }).isVisible())) await f.getByRole("button", { name: "Show view controls" }).click();
  const m = () => f.evaluate(() => ({ zoom: document.documentElement.getAttribute("data-sphinx-preview-zoom") ?? document.body.getAttribute("data-sphinx-preview-zoom"), bodyFont: getComputedStyle(document.querySelector("p")).fontSize,
    graphics: [...document.querySelectorAll("svg, canvas, img")].filter((e) => e.getBoundingClientRect().width > 60).map((e) => { const b = e.getBoundingClientRect(); return `${e.tagName} ${e.closest("[class]")?.getAttribute("class")?.slice(0, 30)} ${Math.round(b.width)}x${Math.round(b.height)}`; }) }));
  console.log(JSON.stringify(await m()));
  for (let i = 0; i < 10; i++) { const b = f.getByRole("button", { name: "Zoom in" }); if (await b.isDisabled()) break; await b.click(); await sleep(300); }
  await sleep(3000); console.log(JSON.stringify(await m())); await shot("zoom-diagrams-200.png", ws + "/..");
  for (let i = 0; i < 10; i++) { await f.getByRole("button", { name: "Zoom out" }).click(); await sleep(300); }
  console.log(JSON.stringify(await m()));
};
