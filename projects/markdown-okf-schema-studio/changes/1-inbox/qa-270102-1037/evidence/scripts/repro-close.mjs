// types in a block editor without Done, then: switch tab (close1), close tab (close2), close tab with a comment box open (close3)
import fs from "node:fs";
export default async ({ page, studio, open, sleep, ws }) => {
  const prep = async (n) => { await open(n); await sleep(1500); const f = await studio(); const em = f.getByRole("button", { name: /edit mode/ }).first(); if ((await em.getAttribute("aria-pressed")) !== "true") await em.click(); await sleep(700); await f.getByText("Bravo paragraph.").click(); await sleep(900); await page.keyboard.press("End"); await page.keyboard.type(" TYPED"); await sleep(400); };
  const disk = (n) => JSON.stringify(fs.readFileSync(ws + "/" + n, "utf8"));
  await prep("close1.md"); await open("other.md"); await sleep(2000); console.log("switch tab   disk", disk("close1.md"));
  await open("close1.md"); await sleep(1500); let f = await studio(); console.log("back: editor", await f.evaluate(() => [...document.querySelectorAll("textarea")].filter(t => t.offsetParent).map(t => t.value)), "page has TYPED", await f.evaluate(() => document.body.innerText.includes("TYPED")), "dirty", /dirty/.test(await page.locator(".tab.active").getAttribute("class")));
  await prep("close2.md"); const tab = page.locator(".tabs-container .tab.active"); await tab.hover(); await tab.locator(".codicon-close, .codicon-close-dirty").first().click(); await sleep(3000);
  console.log("close tab    disk", disk("close2.md"), "dialog:", await page.evaluate(() => [...document.querySelectorAll(".monaco-dialog-box")].map(e => e.innerText.slice(0, 200))), "tabs close2:", await page.locator(".tabs-container .tab", { hasText: "close2" }).count(), await page.locator(".tabs-container .tab", { hasText: "close2" }).getAttribute("class").then(c => /dirty/.test(c)).catch(() => "-"));
};
