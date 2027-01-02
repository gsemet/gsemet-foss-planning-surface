// drag from the Explorer onto the page with Shift, over the lower half of a paragraph
import { disk, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio, command } = c; let f = await edit(c, process.env.F || "drop.md");
  const expand = async (d) => { const r = page.locator(`.explorer-folders-view .monaco-list-row[aria-label="${d}"]`); if ((await r.getAttribute("aria-expanded")) === "false") { await r.click(); await sleep(800); } };
  await expand("docs"); await expand("assets");
  const row = (n) => page.locator(".explorer-folders-view .monaco-list-row", { hasText: n }).first();
  const drop = async (names, target, label) => {
    f = await studio(); const box = await f.getByText(target).first().boundingBox();
    if (names.length > 1) { await row(names[0]).click({ modifiers: ["Control"] }); for (const n of names.slice(1)) await row(n).click({ modifiers: ["Control"] }); await sleep(400); }
    const s = await row(names[0]).boundingBox();
    await f.evaluate(() => { window.__d = window.__d || []; if (!window.__h) { window.__h = 1; for (const t of ["dragenter","dragover","drop"]) window.addEventListener(t, e => { if (t !== "dragover" || window.__d.at(-1)?.[0] !== "dragover") window.__d.push([t, [...e.dataTransfer.types], e.shiftKey]); }, true); } window.__d.length = 0; });
    await page.mouse.move(s.x + 40, s.y + s.height / 2); await page.mouse.down(); await page.mouse.move(s.x + 80, s.y + s.height / 2, { steps: 4 });
    await page.keyboard.down("Shift"); await page.mouse.move(box.x + 60, box.y + box.height * 0.8, { steps: 15 }); await sleep(600); await page.mouse.move(box.x + 62, box.y + box.height * 0.8, { steps: 2 }); await sleep(500);
    await page.screenshot({ path: ws + "/../full.png" });
    await page.mouse.up(); await page.keyboard.up("Shift"); await sleep(2500); await page.keyboard.press("Control+s"); await sleep(1200);
    say("  drag events", await f.evaluate(() => window.__d)); say(label, disk(ws, process.env.F || "drop.md")); say("  tabs", await page.locator(".tabs-container .tab").allInnerTexts());
  };
  await drop(["my notes.md"], "First drop paragraph.", "md with heading");
};
