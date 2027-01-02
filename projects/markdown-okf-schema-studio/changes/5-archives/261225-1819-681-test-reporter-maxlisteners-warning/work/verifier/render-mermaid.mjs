// Usage: node render-mermaid.mjs <pr body .md> <out .png> <repository root>. Draws the body's Mermaid blocks in Chromium.
import * as fs from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";
const [body, out, root] = process.argv.slice(2);
const require = createRequire(path.join(root, "package.json"));
const { chromium } = require("playwright-core");
const blocks = [...fs.readFileSync(body, "utf8").matchAll(/^```mermaid\r?\n([\s\S]*?)^```/gmu)].map((m) => m[1]);
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1000, height: 600 } });
  await page.setContent('<body style="margin:12px;background:#fff"></body>');
  await page.addScriptTag({ path: path.join(root, "node_modules/mermaid/dist/mermaid.min.js") });
  for (const [i, source] of blocks.entries()) {
    const text = await page.evaluate(async ([source, id]) => {
      globalThis.mermaid.initialize({ startOnLoad: false });
      const { svg } = await globalThis.mermaid.render(id, source);
      document.body.insertAdjacentHTML("beforeend", svg);
      return [...document.querySelectorAll(".node, .cluster")].map((n) => n.textContent.trim());
    }, [source, `m${i}`]);
    console.log(`block ${i + 1}: drawn, labels: ${text.join(" | ")}`);
  }
  console.log(`blocks: ${blocks.length}`);
  await page.locator("body").screenshot({ path: out });
} finally {
  await browser.close();
}
