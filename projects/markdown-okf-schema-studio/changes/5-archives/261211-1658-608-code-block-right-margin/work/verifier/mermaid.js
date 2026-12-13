// Verifier probe of CR-608: the diagram of the pull request body parses and draws. Run with cwd = a worktree:
//   node <this file> <pr-body.md>
"use strict";
const path = require("node:path");
const fs = require("node:fs");
const root = process.cwd();
const { chromium } = require(path.join(root, "node_modules/playwright-core"));
const source = fs.readFileSync(process.argv[2], "utf8").match(/```mermaid\r?\n([\s\S]*?)```/)[1];
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent("<!doctype html><body></body>");
  await page.addScriptTag({ path: path.join(root, "node_modules/mermaid/dist/mermaid.min.js") });
  const result = await page.evaluate(async (text) => {
    window.mermaid.initialize({ startOnLoad: false });
    const { svg } = await window.mermaid.render("d", text);
    document.body.innerHTML = svg;
    return {
      version: window.mermaid.version,
      nodes: [...document.querySelectorAll("g.node")].map((n) => n.textContent.trim()),
      edges: document.querySelectorAll("path.flowchart-link").length,
    };
  }, source);
  console.log(JSON.stringify(result));
  await browser.close();
})().catch((error) => { console.error(error.message); process.exit(1); });
