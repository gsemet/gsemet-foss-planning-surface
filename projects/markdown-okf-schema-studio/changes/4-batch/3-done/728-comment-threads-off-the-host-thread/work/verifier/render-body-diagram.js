// Renders each Mermaid block of a PR body in headless Chromium and saves a screenshot.
// Usage: node render-body-diagram.js <worktree> <body.md> <out.png>
const fs = require("node:fs");
const path = require("node:path");

async function main() {
  const [worktree, body, out] = process.argv.slice(2);
  const { chromium } = require(path.join(worktree, "node_modules", "playwright-core"));
  const blocks = [...fs.readFileSync(body, "utf8").matchAll(/```mermaid\r?\n([\s\S]*?)```/g)].map((match) => match[1]);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1100, height: 900 } });
    await page.setContent("<body style='background:#fff;margin:8px'><div id='out'></div></body>");
    await page.addScriptTag({ path: path.join(worktree, "node_modules", "mermaid", "dist", "mermaid.min.js") });
    for (const [index, source] of blocks.entries()) {
      await page.evaluate(async (text) => {
        window.mermaid.initialize({ startOnLoad: false });
        const { svg } = await window.mermaid.render("diagram", text);
        document.getElementById("out").innerHTML = svg;
      }, source);
      await page.locator("#out svg").screenshot({ path: out });
      console.log(`block ${index + 1} of ${blocks.length}: rendered`);
    }
    if (blocks.length === 0) console.log("no mermaid block");
  } finally {
    await browser.close();
  }
}

main().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
