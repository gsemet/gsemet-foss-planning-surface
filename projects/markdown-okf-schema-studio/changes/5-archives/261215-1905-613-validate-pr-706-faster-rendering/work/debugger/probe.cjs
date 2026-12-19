const root = process.argv[2];
const { openPreviewPage } = require(root + "/out/test/page/chartPage.js");
(async () => {
  const doc = ["# D", "", ...Array.from({length: 70}, (_, i) => ["```plantuml", "Alice -> Bob: m" + i, "```", ""]).flat()].join("\n");
  const o = await openPreviewPage(doc, {}, "dark", undefined, "plantuml");
  const { page } = o;
  await page.waitForFunction(() => document.querySelectorAll(".myst-plantuml-diagram[data-render-state]").length === 70, null, {timeout: 60000});
  await page.waitForTimeout(3000);
  console.log(await page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map(d => d.getAttribute("data-plantuml-dark")[0]).join(" ")));
  console.log(await page.evaluate(() => getComputedStyle(document.body).backgroundColor));
  await o.close();
})();
