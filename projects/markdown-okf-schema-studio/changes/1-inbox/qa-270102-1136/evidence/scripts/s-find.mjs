// find and replace: counts, options, Replace, Replace all, undo, regex groups, open editor
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; await c.command("View: Close All Editors"); await c.open("find.md"); let f = await studio(); await sleep(800);
  await f.getByText("The apple and").click(); await sleep(500); await page.keyboard.press("Escape"); await page.keyboard.press("Control+f"); await sleep(1200);
  const bar = () => f.evaluate(() => { const b = document.querySelector("[role=search]") || document.activeElement.closest("div[role], div"); return b?.innerText.replace(/\n/g, " "); });
  const labels = await f.evaluate(() => [...document.querySelector("[role=search]").querySelectorAll("input,button")].map((e) => e.getAttribute("aria-label") || e.innerText)); say("controls", labels);
  const S = f.locator("[role=search]"); const q = S.locator("input").first();
  const find = async (v) => { await q.fill(v); await sleep(800); say("query " + v, await bar()); };
  await find("apple"); await page.keyboard.press("Alt+c"); await sleep(600); say("match case", await bar()); await page.keyboard.press("Alt+w"); await sleep(600); say("+ whole word", await bar()); await page.keyboard.press("Alt+c"); await page.keyboard.press("Alt+w"); await sleep(600);
  await page.keyboard.press("Alt+r"); await find("(ap"); await find("a*"); await page.keyboard.press("Alt+r");
  await find("apple"); await S.locator("button").first().click(); await sleep(600);
  const r = S.locator("input").nth(1); await r.fill("pear"); await r.press("Enter"); await sleep(2000); say("after one replace", await bar());
  await page.keyboard.press("Control+s"); await sleep(1500); say("disk", disk(ws, "find.md"));
  await r.focus(); await page.keyboard.press("Control+Alt+Enter"); await sleep(2500); say("after replace all", await bar()); await page.screenshot({ path: ws + "/../full.png" });
  await page.keyboard.press("Control+s"); await sleep(1500); say("disk", disk(ws, "find.md"));
  await page.keyboard.press("Escape"); await sleep(600); await page.keyboard.press("Control+z"); await sleep(2000); await page.keyboard.press("Control+s"); await sleep(1500); say("after one undo", disk(ws, "find.md"));
};
