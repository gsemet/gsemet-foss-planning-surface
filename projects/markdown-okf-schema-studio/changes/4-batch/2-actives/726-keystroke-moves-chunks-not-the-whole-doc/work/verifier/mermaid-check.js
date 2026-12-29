// Renders the Mermaid blocks of a markdown text (read on stdin) in headless Chromium.
// Usage: gh pr view <n> --json body -q .body | node mermaid-check.js <worktree>
"use strict";
const path = require("node:path");
const fs = require("node:fs");

const worktree = path.resolve(process.argv[2]);
const { chromium } = require(path.join(worktree, "node_modules/playwright-core"));
const blocks = [...fs.readFileSync(0, "utf8").matchAll(/```mermaid\r?\n([\s\S]*?)```/g)].map((match) => match[1]);

(async () => {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.setContent("<!doctype html><body></body>");
    await page.addScriptTag({ path: path.join(worktree, "node_modules/mermaid/dist/mermaid.min.js") });
    for (const [index, source] of blocks.entries()) {
      const answer = await page.evaluate(async (text) => {
        window.mermaid.initialize({ startOnLoad: false });
        try {
          const { svg } = await window.mermaid.render("m", text);
          return `renders, ${svg.length} characters of SVG`;
        } catch (error) {
          return `FAILS: ${error.message}`;
        }
      }, source);
      console.log(`mermaid block ${index + 1} of ${blocks.length}: ${answer}`);
    }
  } finally {
    await browser.close();
  }
})();
