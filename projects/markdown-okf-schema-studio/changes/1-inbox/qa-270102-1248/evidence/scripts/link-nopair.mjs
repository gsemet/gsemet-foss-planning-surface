// control: a Studio tab in the right group that is not part of a pair follows a link
export default async ({ page, studio, openText, command, sleep }) => {
  const groups = async () => page.locator(".editor-group-container").evaluateAll((g) => g.map((x) => [...x.querySelectorAll(".tab")].map((t) => t.innerText.trim() + (t.classList.contains("active") ? "*" : ""))));
  await command("View: Close All Editors"); await sleep(1000);
  await openText("props.md"); await command("View: Split Editor Right"); await openText("nava.md"); await command("Markdown OKF-Schema Studio: Open in Studio at This Line"); await sleep(2500);
  await page.locator(".editor-group-container").last().locator(".tab", { hasText: /^nava.md$/ }).first().click({ button: "middle" }).catch(() => {}); await sleep(2500);
  console.log("before", JSON.stringify(await groups()));
  const f = await studio(); const l = f.getByRole("link", { name: "to B top" }); await l.evaluate((e) => e.scrollIntoView({ block: "center" })); await sleep(900); await l.click(); await sleep(3000);
  console.log("after ", JSON.stringify(await groups()));
};
