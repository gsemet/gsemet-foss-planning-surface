/* Checks the two fenced blocks of the PR body: the thread block reads back, the flowchart renders. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const [tree, bodyFile, shot] = process.argv.slice(2);
const { chromium } = require(path.join(tree, "node_modules", "playwright-core"));
const { readThreadSource } = require(path.join(tree, "out", "src", "core", "comments", "inFileThreads"));
const body = fs.readFileSync(bodyFile, "utf8").replace(/\r\n/g, "\n");
const fence = (language) => body.match(new RegExp("```" + language + "\\n([\\s\\S]*?)\\n```"))[1];

(async () => {
  const [thread] = (await readThreadSource(fence("markdown") + "\n")).threads;
  console.log("thread:", JSON.stringify({ id: thread.id, reason: thread.reason, target: thread.target, pictureFound: thread.pictureFound }));
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    await page.setContent("<div id=\"x\"></div>");
    await page.addScriptTag({ path: path.join(tree, "node_modules", "mermaid", "dist", "mermaid.min.js") });
    const nodes = await page.evaluate(async (source) => {
      window.mermaid.initialize({ startOnLoad: false });
      document.getElementById("x").innerHTML = (await window.mermaid.render("m", source)).svg;
      return [...document.querySelectorAll("#x .node")].map((node) => node.textContent.trim());
    }, fence("mermaid"));
    console.log("flowchart nodes:", JSON.stringify(nodes));
    if (shot) await page.locator("#x svg").screenshot({ path: shot });
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error)); process.exit(1); });
