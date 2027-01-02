export default async ({ page, frames, studio, openText, command, closeAll, sleep, shot, ws }) => {
  await closeAll(); await openText("nava.md"); await command("Markdown: Open Preview to Side"); await command("Markdown OKF-Schema Studio: Open Preview to Side"); await sleep(2500);
  let f;
  const st = async (label) => {
    await sleep(1500); f = await studio();
    const s = await f.evaluate(() => { const b = (n) => [...document.querySelectorAll("button")].find((x) => x.getAttribute("aria-label") === n); const top = [...document.querySelectorAll("h1,h2,p")].find((e) => e.getBoundingClientRect().top >= 0);
      return { h1: document.querySelector("h1")?.textContent.trim(), top: top?.textContent.trim().slice(0, 30), y: Math.round(scrollY), back: !b("Back").disabled, next: !b("Next").disabled, anchor: b("Back") && [...document.querySelectorAll("button[data-anchor-mode]")].map((a) => a.getAttribute("data-anchor-mode") + (a.disabled ? " disabled" : ""))[0] }; });
    const tab = await page.locator(".tab.active").allInnerTexts(); const line = await page.locator(".monaco-editor .active-line-number").first().innerText().catch(() => "-");
    console.log(label.padEnd(28), JSON.stringify(s), "tabs", JSON.stringify(tab), "editor line", line);
  };
  await st("start");
  await f.getByRole("link", { name: "down to Deep" }).click(); await st("anchor link");
  await f.getByRole("button", { name: "Back", exact: true }).click(); await st("Back");
  await f.getByRole("button", { name: "Next", exact: true }).click(); await st("Next");
  await f.getByRole("link", { name: "B again" }).click(); await st("link to navb#twenty");
  await f.getByRole("button", { name: "Back", exact: true }).click(); await st("Back");
  await f.getByRole("button", { name: "Next", exact: true }).click(); await st("Next");
  await f.getByRole("link", { name: "back to A" }).evaluate((e) => e.scrollIntoView()); await sleep(1000);
  await f.getByRole("link", { name: "back to A" }).click(); await st("link back to A");
  await f.evaluate(() => scrollTo(0, 0)); await sleep(800); await f.getByRole("link", { name: "to B section" }).click(); await st("link navb#seven");
  await f.getByRole("button", { name: "Back", exact: true }).click(); await st("Back");
  await f.getByRole("button", { name: "Back", exact: true }).click(); await st("Back 2");
  await f.getByRole("button", { name: "Back", exact: true }).click(); await st("Back 3");
  await page.screenshot({ path: ws + "/../win.png" });
};
