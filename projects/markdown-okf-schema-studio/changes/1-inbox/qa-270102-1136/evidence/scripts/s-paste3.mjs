// where does Ctrl+Shift+V go? watches keydown and paste in the page, and tries the workbench's own input
import { clip, edit, state, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c;
  let f = await edit(c, "history.md");
  await f.getByText("First history line.").first().click(); await sleep(900); await page.keyboard.press("End");
  clip(ws, "text", "https://example.com/plain");
  await f.evaluate(() => { window.__log = []; for (const t of ["keydown", "paste"]) window.addEventListener(t, (e) => setTimeout(() => window.__log.push([t, e.key, e.ctrlKey, e.shiftKey, e.defaultPrevented]), 0), true); });
  for (const k of ["Control+Shift+v", "Control+Shift+V"]) { await page.keyboard.press(k); await sleep(1500); }
  say("page events", await f.evaluate(() => window.__log)); say("text box", (await state(f)).ta);
  await page.keyboard.press("Escape"); await sleep(800);
  await page.keyboard.press("F1"); await sleep(800); await page.keyboard.press("Control+a"); await page.keyboard.press("Control+Shift+v"); await sleep(1000);
  say("workbench input Ctrl+Shift+V", await page.locator(".quick-input-widget input").inputValue()); await page.keyboard.press("Escape");
};
