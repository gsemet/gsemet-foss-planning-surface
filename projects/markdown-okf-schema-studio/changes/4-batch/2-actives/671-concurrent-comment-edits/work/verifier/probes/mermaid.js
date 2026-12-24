// Renders the Mermaid block of the posted body in Chromium. Arguments: worktree, body file.
const fs = require("node:fs");
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

(async () => {
  const body = fs.readFileSync(process.argv[3], "utf8");
  const source = /```mermaid\r?\n([\s\S]*?)```/u.exec(body)[1];
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent("<!doctype html><body></body>");
  await page.addScriptTag({ path: require.resolve("mermaid/dist/mermaid.min.js", { paths: [root] }) });
  const result = await page.evaluate(async (text) => {
    try {
      const { svg } = await window.mermaid.render("d", text);
      return `rendered, ${svg.length} characters, error picture: ${/Syntax error in text/u.test(svg)}`;
    } catch (error) {
      return `failed: ${error.message}`;
    }
  }, source);
  console.log(result);
  await browser.close();
})();
