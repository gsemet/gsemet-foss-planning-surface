export default async ({ page, studio, command, read, sleep }) => {
  await page.locator(".tab", { hasText: "nava.md" }).first().click(); await sleep(2500); await command("File: Save"); await sleep(1500);
  console.log(JSON.stringify(read("nava.md").split("\n").filter((l) => /TYPED/.test(l))), "dirty", await page.locator(".tab.dirty").count());
  const f = await studio(); console.log("page shows:", await f.evaluate(() => [...document.querySelectorAll("p")].filter((p) => /TYPED/.test(p.textContent)).map((p) => p.textContent)));
};
