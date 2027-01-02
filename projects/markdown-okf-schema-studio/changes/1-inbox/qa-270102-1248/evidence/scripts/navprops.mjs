import fs from "node:fs";
export default async ({ page, studio, openText, command, closeAll, read, sleep, edit, ws }) => {
  await sleep(2000);
  await openText("pnav.md"); await sleep(2500); let f = await studio();
  const btn = (n) => f.getByRole("button", { name: n, exact: true });
  await f.getByRole("link", { name: "down" }).click(); await sleep(1500);
  await edit(f); await f.evaluate(() => scrollTo(0, 0)); await sleep(600);
  await f.getByText("Props nav").first().click(); await sleep(1500);
  await page.keyboard.press("Control+a"); await page.keyboard.type("Typed in properties");
  if (!(await btn("Back").isVisible())) await f.getByRole("button", { name: "Show view controls" }).click(); console.log("back enabled", await btn("Back").isEnabled());
  await btn("Back").click(); await sleep(3000); f = await studio();
  console.log("title shown:", await f.evaluate(() => document.body.innerText.includes("Typed in properties")), "y", await f.evaluate(() => scrollY), "dirty", await page.locator(".tab.dirty").count());
  await page.keyboard.press("Control+s"); await sleep(1500); console.log(read("pnav.md").split("\n").slice(0, 3));
  await edit(f, false);
  // Back to a deleted file
  await f.getByRole("link", { name: "to gone" }).evaluate((e) => e.scrollIntoView()); await f.getByRole("link", { name: "to gone" }).click(); await sleep(3000); f = await studio();
  await f.getByRole("link", { name: "return" }).click(); await sleep(3000); f = await studio();
  fs.rmSync(ws + "/gone.md"); await sleep(1500);
  await btn("Back").click(); await sleep(2500);
  console.log("toasts", await page.locator(".notification-list-item-message").allInnerTexts(), "back still enabled", await (await studio()).getByRole("button", { name: "Back", exact: true }).isEnabled());
};
