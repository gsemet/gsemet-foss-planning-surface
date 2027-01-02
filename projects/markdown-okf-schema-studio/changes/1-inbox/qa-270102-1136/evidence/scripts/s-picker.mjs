// palette: list buttons, emoji picker, colour picker
import { disk, edit, state, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c;
  let f = await edit(c, "cite.md");
  await f.getByText("Some claim here.").first().click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" ");
  const buttons = () => f.evaluate(() => [...document.querySelectorAll("button,select")].filter(b => b.offsetParent).map(b => b.getAttribute("aria-label") || b.innerText).join(" | "));
  say("buttons", await buttons());
  await page.keyboard.press("Control+Shift+m"); await sleep(600);
  await page.screenshot({ path: ws + "/../full.png" });
};
