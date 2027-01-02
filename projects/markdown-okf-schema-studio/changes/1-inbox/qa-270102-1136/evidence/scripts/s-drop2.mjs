// drag from the Explorer with raw CDP: intercept the drag the workbench starts, then hand its real data to the page with Shift
import { disk, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; const name = process.env.F || "drop.md"; let f = await edit(c, name);
  for (const d of ["docs", "assets"]) { const r = page.locator(`.explorer-folders-view .monaco-list-row[aria-label="${d}"]`); if ((await r.getAttribute("aria-expanded")) === "false") { await r.click(); await sleep(800); } }
  const row = (n) => page.locator(`.explorer-folders-view .monaco-list-row[aria-label$="${n}"], .explorer-folders-view .monaco-list-row[aria-label^="${n}"]`).first();
  const s = await page.context().newCDPSession(page);
  const m = (type, x, y, extra = {}) => s.send("Input.dispatchMouseEvent", { type, x, y, button: "left", buttons: 1, ...extra });
  const drop = async (names, target, label, before) => {
    f = await studio(); const box = await f.getByText(target).first().boundingBox();
    if (names.length > 1) { for (const n of names) await row(n).click({ modifiers: ["Control"] }); await row(name).click({ modifiers: ["Control"] }); await sleep(400); say("  selected", await page.locator(".explorer-folders-view .monaco-list-row.selected").allInnerTexts()); }
    await f.evaluate(() => { window.__d = window.__d || []; if (!window.__h) { window.__h = 1; for (const t of ["dragenter", "dragover", "drop"]) window.addEventListener(t, (e) => { if (t !== "dragover" || window.__d.at(-1)?.[0] !== "dragover") window.__d.push(t === "drop" ? [t, e.defaultPrevented, e.dataTransfer.getData("text/uri-list").replace(/^.*\/ws\//gm, "…/ws/"), document.querySelectorAll("[data-sphinx-insert-after-line]").length, e.clientY, document.querySelector("button[aria-label*='edit mode']")?.getAttribute("aria-pressed")] : [t]); }, false); } window.__d.length = 0; });
    if (before) await before();
    const r = await row(names[0]).boundingBox(), from = [r.x + 40, r.y + r.height / 2], to = [box.x + 60, box.y + box.height * 0.8];
    let data; s.once("Input.dragIntercepted", (e) => { data = e.data; });
    await s.send("Input.setInterceptDrags", { enabled: true });
    await m("mousePressed", ...from, { clickCount: 1 }); await m("mouseMoved", from[0] + 40, from[1]); await m("mouseMoved", from[0] + 80, from[1]); await sleep(800);
    say("  drag data", data?.items.filter((i) => /uri|resourceurls/.test(i.mimeType)).map((i) => [i.mimeType, i.data.replace(/file:[^",\r\n]*\/ws\//g, "…/ws/")]));
    if (data) {
      await s.send("Input.dispatchKeyEvent", { type: "keyDown", key: "Shift", code: "ShiftLeft", modifiers: 8, windowsVirtualKeyCode: 16 });
      const d = (type) => s.send("Input.dispatchDragEvent", { type, x: to[0], y: to[1], data, modifiers: 8 });
      await d("dragEnter"); for (let i = 0; i < 4; i++) { await s.send("Input.dispatchDragEvent", { type: "dragOver", x: to[0] + i * 3, y: to[1], data, modifiers: 8 }); await sleep(300); }
      say("  iframe pointer-events", await page.evaluate(() => [...document.querySelectorAll("iframe.webview")].map((e) => [getComputedStyle(e).pointerEvents, e.offsetParent !== null || e.getBoundingClientRect().height > 0])));
      // the webview is its own target: give it the same drag at its own coordinates
      const owner = f.parentFrame(); const o = await (await owner.frameElement()).boundingBox();
      let w; try { w = await page.context().newCDPSession(owner); } catch (e) { say("  no own target", e.message.slice(0, 100)); }
      if (w) { const dw = (type) => w.send("Input.dispatchDragEvent", { type, x: to[0] - o.x, y: to[1] - o.y, data, modifiers: 8 }); await dw("dragEnter"); await dw("dragOver"); await sleep(600); await dw("dragOver"); await page.screenshot({ path: ws + "/../full2.png" }); await dw("drop"); await sleep(500); }
      await page.screenshot({ path: ws + "/../full.png" });
      await d("drop"); await sleep(300);
      await s.send("Input.dispatchKeyEvent", { type: "keyUp", key: "Shift", code: "ShiftLeft", windowsVirtualKeyCode: 16 });
    }
    await m("mouseReleased", ...to, { buttons: 0 }); await s.send("Input.setInterceptDrags", { enabled: false });
    await sleep(2500); f = await studio(); say("  page events", await f.evaluate(() => window.__d)); say("  status", await f.evaluate(() => [...document.querySelectorAll("[role=status]")].map((e) => e.innerText)));
    const dirty = () => page.locator(".tab.active").getAttribute("class").then((c) => /dirty/.test(c));
    await page.keyboard.press("Control+s"); await sleep(1500); say("  dirty after Ctrl+S (no click)", await dirty());
    await page.mouse.click(420, 600); await sleep(500); await page.keyboard.press("Control+s"); await sleep(1500); say("  dirty after click + Ctrl+S", await dirty()); say(label, disk(ws, name));
    if (process.env.UNDO) { await page.keyboard.press("Control+z"); await sleep(2000); await page.keyboard.press("Control+s"); await sleep(1500); say("  after one Ctrl+Z", disk(ws, name)); }
  };
  const steps = JSON.parse(process.env.STEPS);
  for (const [names, target, label] of steps) await drop(names, target, label);
};
