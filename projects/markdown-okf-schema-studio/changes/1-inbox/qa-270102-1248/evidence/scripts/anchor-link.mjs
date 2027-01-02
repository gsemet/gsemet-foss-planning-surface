// usage: ... anchor-link.mjs <side|pair> : Anchor off, then follow a link; what does the button say, and do the panes follow?
export default async ({ page, studio, openText, command, sleep, ws, args }) => {
  await command("View: Close All Editors"); await sleep(1000);
  await openText("nava.md");
  if (args[0] === "side") await command("Markdown OKF-Schema Studio: Open Preview to Side");
  else { await command("Markdown OKF-Schema Studio: Open in Studio at This Line"); await sleep(2500); await page.locator(".tab", { hasText: /^nava.md$/ }).first().click({ button: "middle" }); await sleep(1500); await command("View: Split Editor Right"); }
  await sleep(3500);
  let f = await studio(), a;
  const show = async (label) => { await sleep(2500); f = await studio(); a = f.locator("button[data-anchor-mode]"); if (!(await a.isVisible())) await f.getByRole("button", { name: "Show view controls" }).click();
    console.log(label.padEnd(30), JSON.stringify(await page.locator(".tab.active").allInnerTexts()), "| button:", await a.getAttribute("data-anchor-mode"), "| pressed", await a.getAttribute("aria-pressed"), "|", await a.getAttribute("title")); };
  const link = async (name) => { const l = f.getByRole("link", { name }); await l.evaluate((e) => e.scrollIntoView({ block: "center" })); await sleep(900); await l.click(); await sleep(2000); };
  await show("start");
  await a.click(); await show("Anchor pressed (off)");
  await link("to B top"); await show("link to navb");
  await page.screenshot({ path: `${ws}/../anchor-after-link-${args[0]}.png` });
  await a.click(); await show("Anchor pressed once");
  await a.click(); await show("Anchor pressed twice");
};
