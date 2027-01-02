// usage: FILE=<name.md> MODE=append|none node q.mjs <worktree> repro-external.mjs
import fs from "node:fs";
export default async ({ page, studio, open, sleep, ws }) => {
  const name = process.env.FILE, file = ws + "/" + name, t0 = Date.now();
  const log = (l) => console.log(((Date.now()-t0)/1000).toFixed(1).padStart(5), l.padEnd(34), JSON.stringify(fs.readFileSync(file,"utf8").split("\n").filter(x=>/Bravo|Appended/.test(x))), "tabdirty=" );
  const dirty = () => page.locator(".tab.active").getAttribute("class").then(c=>c.includes("dirty"));
  const say = async (l) => { console.log(((Date.now()-t0)/1000).toFixed(1).padStart(5), l.padEnd(22), "disk:", JSON.stringify(fs.readFileSync(file,"utf8").split("\n").filter(x=>/Bravo|Appended/.test(x))), "dirty:", await dirty()); };
  await open(name); let f = await studio();
  if ((await f.getByRole("button", { name: /edit mode/ }).getAttribute("aria-pressed")) !== "true") await f.getByRole("button", { name: /edit mode/ }).click(); await sleep(700);
  await f.getByText("Bravo paragraph.").click(); await sleep(1000); await page.keyboard.press("End"); await page.keyboard.type(" MINE"); await say("typed");
  if (process.env.MODE === "append") { fs.appendFileSync(file, "\nAppended by another tool.\n"); await sleep(4000); await say("appended +4s"); }
  await page.keyboard.press("Control+Enter"); await sleep(3000); await say("Done +3s");
  await page.keyboard.press("Control+s"); await sleep(3000); await say("Ctrl+S +3s");
  await sleep(5000); await say("+8s");
  console.log("notifications:", await page.evaluate(() => [...document.querySelectorAll(".notification-list-item-message")].map(e=>e.innerText)));
  await page.screenshot({ path: process.env.EV + "/16-" + name + ".png" });
};
