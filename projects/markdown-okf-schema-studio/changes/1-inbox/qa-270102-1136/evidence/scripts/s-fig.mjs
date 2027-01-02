// Edit figure form over an existing figure, checks, apply, undo; Figure button on a plain paragraph
import { disk, state, say, edit } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws, studio } = c; let f = await edit(c, "fig.md");
  await f.locator("figure").first().hover(); await sleep(800); await f.getByRole("button", { name: /Edit figure/ }).click(); await sleep(1500);
  const form = () => f.evaluate(() => [...document.querySelectorAll("input,textarea,select")].filter(e => e.offsetParent).map(e => (e.getAttribute("aria-label") || e.labels?.[0]?.innerText || e.name || e.tagName).split("\n")[0] + "=" + e.value));
  say("form", await form()); await page.screenshot({ path: ws + "/../full.png" });
};
