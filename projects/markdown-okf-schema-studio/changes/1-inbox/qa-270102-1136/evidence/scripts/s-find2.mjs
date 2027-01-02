// Replace one by one from the first match (in the front matter), then from a body match, regex groups, open editor
import { disk, state, say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; await c.command("View: Close All Editors"); await c.open("find.md"); let f = await studio(); await sleep(800);
  await f.getByText("The apple and").click(); await sleep(500); await page.keyboard.press("Escape"); await page.keyboard.press("Control+f"); await sleep(1200);
  const S = f.locator("[role=search]"); const q = S.locator("input").first(), r = S.locator("input").nth(1);
  const bar = () => f.evaluate(() => document.querySelector("[role=search]").innerText.replace(/\n/g, " "));
  const changed = () => disk(ws, "find.md").split("\n").filter((l) => /pear\b|\[pear|2026|11\/03|03\/11/.test(l.replace("pineapple", "")));
  await q.fill("apple"); await sleep(800); await S.getByRole("button", { name: "Toggle replace" }).click(); await r.fill("pear");
  for (let i = 1; i <= 3; i++) { await r.press("Enter"); await sleep(2000); await page.keyboard.press("Control+s"); await sleep(1200); say("Enter #" + i + " bar", await bar()); say("  changed lines", changed()); await r.focus(); }
  await S.getByRole("button", { name: "Replace", exact: true }).click(); await sleep(2000); say("Replace button bar", await bar()); say("  changed lines", changed()); await page.screenshot({ path: ws + "/../full.png" });
  await S.getByRole("button", { name: /^Next match/ }).click(); await sleep(800); say("after Next", await bar()); await r.press("Enter"); await sleep(2000); await page.keyboard.press("Control+s"); await sleep(1200); say("  Enter: changed lines", changed()); say("  bar", await bar());
  await q.fill("(\\d{4})-(\\d\\d)-(\\d\\d)"); await S.getByRole("button", { name: /regular expression/ }).click(); await sleep(800); say("date regex", await bar()); await r.fill("$3/$2/$1 ($&) $$"); await r.focus(); await page.keyboard.press("Control+Alt+Enter"); await sleep(2500); await page.keyboard.press("Control+s"); await sleep(1200); say("regex replace all", disk(ws, "find.md").split("\n").filter((l) => /Release/.test(l)));
  await page.keyboard.press("Escape"); await sleep(600);
  await f.getByRole("button", { name: /edit mode/ }).first().click(); await sleep(800); await f.getByText("The apple and").or(f.getByText("The pear and")).first().click(); await sleep(900);
  await f.getByRole("button", { name: "Bold", exact: true }).focus(); await page.keyboard.press("Control+f"); await sleep(1200);
  say("open editor: bar", await f.evaluate(() => { const s = document.querySelector("[role=search]"); return s && s.getBoundingClientRect().height ? { text: s.innerText.replace(/\n/g, " "), disabled: [...s.querySelectorAll("input")].map((i) => i.disabled || i.readOnly) } : "no bar"; }));
};
