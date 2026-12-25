// Renders each mermaid block of the PR body with the repository's mermaid, in Chromium; reads only.
// usage: node mermaid-check.cjs <pr-body.md> <worktree>
const fs = require("node:fs");
const path = require("node:path");

const [bodyFile, worktree] = process.argv.slice(2);
const { chromium } = require(path.join(worktree, "node_modules/playwright-core"));

(async () => {
  const body = fs.readFileSync(bodyFile, "utf8").replace(/\r/g, "");
  const blocks = [...body.matchAll(/```mermaid\n([\s\S]*?)```/g)].map((match) => match[1]);
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.setContent("<!doctype html><html><body></body></html>");
    await page.addScriptTag({ path: path.join(worktree, "node_modules/mermaid/dist/mermaid.min.js") });
    for (const [index, source] of blocks.entries()) {
      const result = await page.evaluate(async (text) => {
        window.mermaid.initialize({ startOnLoad: false });
        const { svg } = await window.mermaid.render("diagram", text);
        const holder = document.createElement("div");
        holder.innerHTML = svg;
        return { nodes: holder.querySelectorAll(".node").length, labels: [...holder.querySelectorAll(".node")].map((node) => node.textContent) };
      }, source);
      console.log(`block ${index + 1}: rendered, ${result.nodes} nodes: ${JSON.stringify(result.labels)}`);
    }
    console.log(`mermaid blocks: ${blocks.length}`);
  } finally {
    await browser.close();
  }
})().catch((error) => {
  console.error(error.message);
  process.exitCode = 1;
});
