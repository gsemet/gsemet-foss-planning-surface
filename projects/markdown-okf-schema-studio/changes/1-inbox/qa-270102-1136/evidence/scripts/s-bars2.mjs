// bar tooltip, click, Escape, removed marker, Diff button, Side-by-side, edit mode, commit
import { execFileSync } from "node:child_process";
import { say } from "./h.mjs";
export default async (c) => {
  const { page, sleep, ws } = c; let f = await c.studio();
  const fr = await page.locator("iframe.webview:visible").first().boundingBox();
  const yOf = async (t) => { const b = await f.getByText(t, { exact: true }).first().boundingBox(); return b.y + b.height / 2; };
  const cards = () => f.evaluate(() => [...document.querySelectorAll("[data-okf-sbs-side], [data-okf-sbs-replaced], [class*=sbs]")].filter((e) => e.getBoundingClientRect().height).map((e) => (e.innerText || "").slice(0, 60).replace(/\n/g, " ")).slice(0, 8));
  const tip = () => f.evaluate(() => [...document.querySelectorAll("[role=tooltip], [class*=tooltip]")].filter((e) => e.getBoundingClientRect().height && getComputedStyle(e).opacity !== "0").map((e) => e.innerText.slice(0, 100)));
  const y = await yOf("Has now changed."); await page.mouse.move(363, y); await sleep(900); say("tooltip on bar", await tip());
  await page.mouse.click(363, y); await sleep(900); say("click on bar", await cards()); await page.screenshot({ path: ws + "/../full2.png" });
  await page.keyboard.press("Escape"); await sleep(700); say("after Escape", await cards());
  await page.mouse.click(365, 458); await sleep(900); say("click removed marker", await cards()); await page.mouse.click(365, 458); await sleep(900); say("second click", await cards());
  const labels = () => f.evaluate(() => [...document.querySelectorAll("button")].filter((b) => b.offsetParent).map((b) => b.getAttribute("aria-label") + (b.getAttribute("aria-pressed") ? "=" + b.getAttribute("aria-pressed") : "")));
  await f.getByRole("button", { name: "Show view controls" }).click(); await sleep(900); say("buttons", await labels());
  await f.getByRole("button", { name: /incoming|changes since|change marks/i }).first().click(); await sleep(900); await page.mouse.move(700, 800); await sleep(500); await page.screenshot({ path: ws + "/../full2.png" }); say("after Diff off buttons", (await labels()).filter((l) => /change|diff|side/i.test(l)));
  await f.getByRole("button", { name: /incoming|changes since|change marks/i }).first().click(); await sleep(900);
  await f.getByRole("button", { name: /side.by.side/i }).first().click(); await sleep(1500); await page.screenshot({ path: ws + "/../full.png" });
  await f.getByRole("button", { name: /edit mode/ }).first().click(); await sleep(1200); say("edit mode: sbs buttons", (await labels()).filter((l) => /side|edit mode/i.test(l))); say("edit mode cards", await cards()); await page.screenshot({ path: ws + "/../full3.png" });
  await f.getByRole("button", { name: /edit mode/ }).first().click(); await sleep(900);
  execFileSync("git", ["-C", ws, "commit", "-qm", "bars", "bars.md"]); await sleep(6000); await page.screenshot({ path: ws + "/../full4.png" });
};
