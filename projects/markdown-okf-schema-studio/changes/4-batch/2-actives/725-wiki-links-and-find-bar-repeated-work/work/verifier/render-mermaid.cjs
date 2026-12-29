// Usage: node render-mermaid.cjs <worktree> <body.md> <png>
const fs = require("fs");
const path = require("path");
const { createRequire } = require("module");
const [root, body, png] = process.argv.slice(2);
const { chromium } = createRequire(path.join(root, "package.json"))("playwright-core");
(async () => {
  const source = /```mermaid\r?\n([\s\S]*?)```/.exec(fs.readFileSync(body, "utf8"))[1];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 800 } });
  await page.setContent("<body style='margin:16px;background:#fff'><div id='out'></div></body>");
  await page.addScriptTag({ path: path.join(root, "node_modules/mermaid/dist/mermaid.min.js") });
  await page.evaluate(async (text) => {
    window.mermaid.initialize({ startOnLoad: false });
    document.getElementById("out").innerHTML = (await window.mermaid.render("d", text)).svg;
  }, source);
  await page.locator("#out").screenshot({ path: png });
  await browser.close();
  console.log("rendered");
})();
