const path = require("path"), fs = require("fs");
const [root, bodyFile] = process.argv.slice(2);
const { chromium } = require(path.join(root, "node_modules/playwright-core"));
(async () => {
  const source = /```mermaid\r?\n([\s\S]*?)```/.exec(fs.readFileSync(bodyFile, "utf8"))[1];
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.setContent("<body></body>");
    await page.addScriptTag({ path: path.join(root, "node_modules/mermaid/dist/mermaid.min.js") });
    console.log(await page.evaluate(async (text) => {
      mermaid.initialize({ startOnLoad: false });
      const { svg } = await mermaid.render("m", text);
      document.body.innerHTML = svg;
      return "rendered; nodes: " + [...document.querySelectorAll(".node, .cluster")].map((n) => n.textContent.trim()).join(" | ");
    }, source));
  } finally { await browser.close(); }
})().catch((e) => { console.error(String(e)); process.exit(1); });
