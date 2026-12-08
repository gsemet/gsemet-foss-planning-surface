"use strict";
// Renders the Mermaid block of a PR body in headless Chromium, with the worktree's own mermaid and
// Playwright. usage: node mermaid-probe.js <worktree> <body.md> <png>
const { createRequire } = require("node:module");
const fs = require("node:fs");
const path = require("node:path");

const [root, body, png] = process.argv.slice(2);
const need = createRequire(path.join(path.resolve(root), "package.json"));

(async () => {
  const block = /```mermaid\r?\n([\s\S]*?)```/u.exec(fs.readFileSync(body, "utf8"))?.[1];
  if (!block) throw new Error("no mermaid block");
  const { chromium } = need("playwright-core");
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ viewport: { width: 900, height: 700 } });
    await page.setContent("<div id='out' style='background:#fff'></div>");
    await page.addScriptTag({ path: path.join(path.resolve(root), "node_modules", "mermaid", "dist", "mermaid.min.js") });
    const labels = await page.evaluate(async (source) => {
      window.mermaid.initialize({ startOnLoad: false });
      const { svg } = await window.mermaid.render("diagram", source);
      document.getElementById("out").innerHTML = svg;
      return Array.from(document.querySelectorAll("#out text")).map((node) => node.textContent.trim()).filter(Boolean);
    }, block);
    console.log(`rendered; ${labels.length} labels: ${[...new Set(labels)].join(" | ")}`);
    await page.locator("#out svg").screenshot({ path: png });
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error)); process.exit(1); });
