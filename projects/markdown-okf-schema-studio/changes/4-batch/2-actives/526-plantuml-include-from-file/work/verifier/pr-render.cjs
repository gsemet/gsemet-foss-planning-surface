// CR-526 Verifier: parse and draw each mermaid block of the posted PR description with the repository's mermaid.
// node <this file> <worktree> <pr json from `gh pr view --json body`> <screenshot path>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const [worktree, prJson, shot] = process.argv.slice(2);
const requireWt = createRequire(path.join(worktree, "package.json"));
const { chromium } = requireWt("playwright-core");
const body = JSON.parse(fs.readFileSync(prJson, "utf8")).body.replace(/\r/g, "");
const blocks = [...body.matchAll(/```mermaid\n([\s\S]*?)```/g)].map((m) => m[1]);
const dist = path.join(path.dirname(requireWt.resolve("mermaid/package.json")), "dist", "mermaid.min.js");
(async () => {
  console.log("mermaid blocks:", blocks.length, "images in the body:", (body.match(/!\[[^\]]*\]\(|<img\b/g) || []).length, "STALE marks:", (body.match(/STALE/g) || []).length);
  console.log("sections:", (body.match(/^## .*$/gm) || []).join(" | "));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 600 } });
  await page.setContent("<!doctype html><html><body><div id=host></div></body></html>");
  await page.addScriptTag({ path: dist });
  for (const [i, code] of blocks.entries()) {
    const out = await page.evaluate(async (text) => {
      window.mermaid.initialize({ startOnLoad: false });
      const { svg } = await window.mermaid.render("m", text);
      document.getElementById("host").innerHTML = svg;
      return [...document.querySelectorAll("#host text.messageText")].map((t) => t.textContent);
    }, code);
    console.log(`block ${i + 1}: drawn, messages in order:`, JSON.stringify(out));
    await page.locator("#host svg").screenshot({ path: shot });
  }
  await browser.close();
})().catch((error) => { console.error(error.message); process.exit(1); });
