// replace field while a block editor is open: disabled, with a reason?
import { say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws } = c; let f = await edit(c, "find.md");
  await f.getByText("The apple and").click(); await sleep(900);
  await f.getByRole("button", { name: "Bold", exact: true }).focus(); await page.keyboard.press("Control+f"); await sleep(1200);
  const S = f.locator("[role=search]"); await S.locator("input").first().fill("apple"); await sleep(500); await S.getByRole("button", { name: "Toggle replace" }).click(); await sleep(700);
  say("bar", await f.evaluate(() => { const s = document.querySelector("[role=search]"); return { text: s.innerText.replace(/\n/g, " "), inputs: [...s.querySelectorAll("input")].map((i) => [i.getAttribute("aria-label"), i.disabled, i.title]) }; }));
  await page.screenshot({ path: ws + "/../full.png" });
};
