// count has "maximum": 10 in _schema/note.schema.json. Enter first, disk read, then Ctrl+S.
import fs from "node:fs";
export default async ({ page, studio, open, sleep, ws }) => {
  const file = ws + "/bundle/docs/typed.md";
  fs.writeFileSync(file, fs.readFileSync(file, "utf8").replace(/count: \d+/, "count: 2")); await sleep(2500);
  await open("typed.md"); let f = await studio();
  const em = f.getByRole("button", { name: /edit mode/ }).first(); if ((await em.getAttribute("aria-pressed")) !== "true") await em.click(); await sleep(700);
  const say = async (l) => { f = await studio(); console.log(l.padEnd(20), fs.readFileSync(file, "utf8").match(/count: .*/)[0], "| inputs:", JSON.stringify(await f.evaluate(() => [...document.querySelectorAll("input[type=number]")].map(i => i.value))), "| status:", JSON.stringify(await f.evaluate(() => [...document.querySelectorAll("[role=status],[role=alert]")].map(e => e.innerText).filter(Boolean))), "| tab dirty:", /dirty/.test(await page.locator(".tab.active").first().getAttribute("class"))); };
  await f.locator("td", { hasText: /^\s*2\s*$/ }).first().click(); await sleep(700); await page.keyboard.press("Control+a"); await sleep(400); await page.keyboard.type("99"); await say("typed");
  await page.keyboard.press("Enter"); await sleep(2000); await say("after Enter");
  await page.keyboard.press("Control+s"); await sleep(2000); await say("after Ctrl+S");
  await page.screenshot({ path: process.env.EV + "/31-maximum.png" });
};
