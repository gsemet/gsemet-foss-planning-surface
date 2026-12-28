// Parses and renders each mermaid block of the PR body in Chromium, with the worktree's own mermaid and playwright.
const fs = require("fs");
const [body, root] = process.argv.slice(2);
const { chromium } = require(root + "/node_modules/playwright-core");
(async () => {
  const blocks = [...fs.readFileSync(body, "utf8").replace(/\r/g, "").matchAll(/```mermaid\n([\s\S]*?)```/g)].map((m) => m[1]);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent("<div></div>");
  await page.addScriptTag({ path: root + "/node_modules/mermaid/dist/mermaid.min.js" });
  for (const [i, source] of blocks.entries()) {
    const out = await page.evaluate(async ({ source, i }) => {
      try { mermaid.initialize({ startOnLoad: false }); const { svg } = await mermaid.render("m" + i, source); return "rendered, " + svg.length + " chars"; }
      catch (error) { return "FAILED " + error.message; }
    }, { source, i });
    console.log(`block ${i + 1} (${source.split("\n")[0]}): ${out}`);
  }
  await browser.close();
})();
