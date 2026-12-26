// Renders the mermaid block of a PR body with the worktree's mermaid in Chromium.
// Usage: node render_mermaid.js <worktree> <body.md> <out.png>
const fs = require("fs");
const path = require("path");
const [worktree, body, out] = process.argv.slice(2);
const { chromium } = require(path.join(worktree, "node_modules", "playwright-core"));

(async () => {
  const text = fs.readFileSync(body, "utf8").replace(/\r/g, "");
  const blocks = [...text.matchAll(/```mermaid\n([\s\S]*?)```/g)].map((m) => m[1]);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 1200, height: 500 } });
    await page.setContent("<div id='out'></div>");
    await page.addScriptTag({ path: path.join(worktree, "node_modules", "mermaid", "dist", "mermaid.min.js") });
    for (const [index, source] of blocks.entries()) {
      await page.evaluate(async (code) => {
        window.mermaid.initialize({ startOnLoad: false });
        const { svg } = await window.mermaid.render("d", code);
        document.getElementById("out").innerHTML = svg;
      }, source);
      console.log(`block ${index + 1}: rendered`);
      await page.locator("#out").screenshot({ path: out });
    }
    console.log(`mermaid blocks: ${blocks.length}`);
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error.message);
  process.exit(1);
});
