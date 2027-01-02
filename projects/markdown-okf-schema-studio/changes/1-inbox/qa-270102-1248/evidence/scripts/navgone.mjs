// usage: ... navgone.mjs <close|keep> : Back to a file deleted meanwhile
import fs from "node:fs";
export default async ({ page, studio, openText, sleep, command, ws, args }) => {
  await command("View: Close All Editors"); await sleep(1000);
  fs.writeFileSync(ws + "/gone.md", "# Gone\n\n[return](pnav.md)\n"); await sleep(1500);
  const where = async (label) => { await sleep(2500); console.log(label.padEnd(26), "active:", JSON.stringify(await page.locator(".tab.active").allInnerTexts()), "tabs:", JSON.stringify(await page.locator(".tab").allInnerTexts()),
    "notifications:", JSON.stringify(await page.locator(".notification-list-item-message").allInnerTexts())); };
  await openText("gone.md"); let f = await studio(); await where("open gone.md");
  await f.getByRole("link", { name: "return" }).click(); await sleep(3000); f = await studio(); await where("follow link to pnav");
  if (args[0] === "close") { await page.locator(".tab", { hasText: "gone.md" }).click(); await sleep(1000); await command("View: Close Editor"); await sleep(1500); await where("gone.md tab closed"); }
  fs.rmSync(ws + "/gone.md"); await sleep(2000); await where("gone.md deleted");
  f = await studio();
  const back = f.getByRole("button", { name: "Back", exact: true });
  if (!(await back.isVisible())) await f.getByRole("button", { name: "Show view controls" }).click();
  await back.click(); await where("after Back");
  await page.screenshot({ path: `${ws}/../back-deleted-${args[0]}.png` });
};
