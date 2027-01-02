// usage: ... sync.mjs <side|pair> : Anchor and two-way scroll synchronisation
export default async ({ page, studio, openText, command, sleep, ws, args }) => {
  await command("View: Close All Editors"); await sleep(1000);
  if (args[0] === "side") { await openText("nava.md"); await command("Markdown OKF-Schema Studio: Open Preview to Side"); }
  else { await openText("nava.md"); await command("Markdown OKF-Schema Studio: Open in Studio at This Line"); await sleep(2500); await page.locator(".tab", { hasText: /^nava.md$/ }).first().click({ button: "middle" }); await sleep(1500); await command("View: Split Editor Right"); }
  await sleep(3500);
  let f = await studio();
  const anchor = () => f.locator("button[data-anchor-mode]");
  if (!(await anchor().isVisible())) await f.getByRole("button", { name: "Show view controls" }).click();
  const editorTop = async () => Math.min(...(await page.locator(".monaco-editor .line-numbers").evaluateAll((els) => els.filter((e) => { const r = e.getBoundingClientRect(); const v = e.closest(".monaco-editor").getBoundingClientRect(); return r.top >= v.top - 2 && r.height > 0; }).map((e) => Number(e.textContent)))));
  const pv = () => f.evaluate(() => { const e = [...document.querySelectorAll("[data-line]")].find((x) => x.getBoundingClientRect().top >= 0 && x.getBoundingClientRect().height > 0); return Number(e.getAttribute("data-line")) + 1; });
  const state = async (label) => { await sleep(1500); console.log(label.padEnd(34), "editor line", await editorTop(), "| preview line", await pv(), "| anchor", await anchor().getAttribute("data-anchor-mode"), (await anchor().isDisabled()) ? "disabled" : "", "|", await anchor().getAttribute("title")); };
  const over = async (loc) => { const b = await loc.boundingBox(); await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2); };
  const wheel = async (side, dy) => { await over(side === "editor" ? page.locator(".part.editor .monaco-editor .editor-scrollable").first() : page.locator("iframe.webview:visible").last()); for (let i = 0; i < 6; i++) { await page.mouse.wheel(0, dy / 6); await sleep(120); } };
  await state("start");
  await wheel("editor", 1500); await state("wheel editor down");
  await wheel("editor", 1000); await state("wheel editor down again");
  await wheel("preview", 1500); await state("wheel preview down");
  await wheel("preview", -2000); await state("wheel preview up");
  await anchor().click(); await state("Anchor off");
  await wheel("editor", 1500); await state("off: wheel editor");
  await wheel("preview", 700); await state("off: wheel preview");
  await anchor().click(); await state("Anchor on again");
  await wheel("preview", 20000); await state("preview to the bottom");
  await wheel("preview", -30000); await state("preview to the top");
  await page.screenshot({ path: `${ws}/../sync-${args[0]}.png` });
  if (args[0] === "pair") {
    const names = async () => JSON.stringify(await page.locator(".tab.active").allInnerTexts());
    const link = async () => { f = await studio(); const l = f.getByRole("link", { name: "to B top" }); await l.evaluate((e) => e.scrollIntoView({ block: "center" })); await sleep(800); await l.click(); await sleep(3000); f = await studio(); };
    await link(); console.log("link, anchor on ->", await names());
    await f.getByRole("button", { name: "Back", exact: true }).click(); await sleep(3000); f = await studio(); console.log("Back ->", await names());
    await f.getByRole("button", { name: "Next", exact: true }).click(); await sleep(3000); f = await studio(); console.log("Next ->", await names());
    await f.getByRole("button", { name: "Back", exact: true }).click(); await sleep(3000); f = await studio();
    await anchor().click(); await sleep(800); await link(); console.log("link, anchor off ->", await names());
    console.log("before relink:", await anchor().getAttribute("title")); await anchor().click(); await sleep(6000); f = await studio(); console.log("anchor on again ->", await names(), await anchor().getAttribute("title"), "disabled", await anchor().isDisabled()); await page.screenshot({ path: `${ws}/../relink.png` });
  }
};
