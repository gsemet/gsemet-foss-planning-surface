// Ctrl+Shift+V of an address, plain text and rich content
import { clip, disk, edit, state, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c;
  let f = await edit(c, "history.md");
  await f.getByText("First history line.").first().click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" ");
  const p = async (l, k) => { await page.keyboard.press(k); await sleep(2000); say(l, (await state(await studio())).ta); say("  overlay", await page.evaluate(() => document.querySelector(".quick-input-widget")?.offsetParent ? document.querySelector(".quick-input-widget").innerText.slice(0, 100) : null)); say("  tabs", await page.locator(".tabs-container .tab").allInnerTexts()); };
  clip(ws, "text", "https://example.com/plain"); await p("ctrl+shift+v url", "Control+Shift+v");
  clip(ws, "text", "just words"); await p("ctrl+shift+v words", "Control+Shift+v");
  clip(ws, "html", "<b>bold html</b>"); await p("ctrl+shift+v html", "Control+Shift+v");
  await p("ctrl+v html", "Control+v");
  await page.keyboard.press("Escape"); await sleep(800);
};
