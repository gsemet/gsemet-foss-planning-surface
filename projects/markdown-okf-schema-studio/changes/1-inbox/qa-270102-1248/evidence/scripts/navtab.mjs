export default async ({ page, studio, openText, closeAll, command, read, sleep, edit, ws }) => {
  await closeAll(); await command("View: Close All Editors"); await command("View: Reopen Closed Editor"); await command("View: Close All Editors"); await openText("nava.md"); await sleep(2500); if ((await page.locator("iframe.webview:visible").count()) === 0) { await command("Markdown OKF-Schema Studio: Open in Studio at This Line"); await command("View: Close Other Editors in Group"); }
  let f;
  const st = async (label) => {
    await sleep(2500); f = await studio();
    const s = await f.evaluate(() => { const b = (n) => [...document.querySelectorAll("button")].find((x) => x.getAttribute("aria-label") === n); const top = [...document.querySelectorAll("h1,h2,p")].find((e) => e.getBoundingClientRect().top >= 0);
      return { h1: document.querySelector("h1")?.textContent.trim(), top: top?.textContent.trim().slice(0, 40), back: !b("Back").disabled, next: !b("Next").disabled, editor: document.querySelector("textarea")?.value.slice(0, 60) }; });
    console.log(label.padEnd(30), JSON.stringify(s), "tabs", JSON.stringify(await page.locator(".tab").allInnerTexts()), "dirty", await page.locator(".tab.dirty").count());
  };
  const btn = (n) => f.getByRole("button", { name: n, exact: true });
  const link = async (name) => { const l = f.getByRole("link", { name }); await l.evaluate((e) => e.scrollIntoView({ block: "center" })); await sleep(700); await l.click(); };
  await st("start (Studio tab)");
  await link("to B section"); await st("link navb#seven");
  await btn("Back").click(); await st("Back");
  await btn("Next").click(); await st("Next");
  await link("back to A"); await st("link back to A");
  await link("down to Deep"); await st("anchor");
  await btn("Back").click(); await st("Back");
  // typed text, then Back with the block editor open
  await edit(f); await f.getByText("Text of part 1. Lorem", { exact: false }).first().click(); await sleep(1500);
  await page.keyboard.press("Control+End"); await page.keyboard.type(" TYPEDBACK"); await st("typing");
  await btn("Back").click(); await st("Back with editor open");
  console.log("  file has typed text:", read("nava.md").includes("TYPEDBACK"));
  await btn("Next").click(); await st("Next");
  // Ctrl+click a link with another block editor open
  await edit(f); await f.getByText("Text of part 2. Lorem", { exact: false }).first().click(); await sleep(1500);
  await page.keyboard.press("Control+End"); await page.keyboard.type(" TYPEDLINK");
  await f.getByRole("link", { name: "to B top" }).click({ modifiers: ["Control"] }); await st("ctrl+click link, editor open");
  console.log("  file has typed text:", read("nava.md").includes("TYPEDLINK"), "lines", JSON.stringify(read("nava.md").split("\n").filter((l) => /TYPED/.test(l))));
  await page.screenshot({ path: ws + "/../win.png" });
};
