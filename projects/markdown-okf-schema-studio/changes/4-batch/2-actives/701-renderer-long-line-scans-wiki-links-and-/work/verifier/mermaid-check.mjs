// Renders the mermaid block of the posted PR body in headless Chromium, with the repository's mermaid.
// Arguments: the worktree, the posted body, the screenshot to write.
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join } from "node:path";

const [worktree, bodyFile, shot] = process.argv.slice(2);
const require = createRequire(join(worktree, "package.json"));
const { chromium } = require("playwright-core");
const block = /```mermaid\n([\s\S]*?)```/.exec(readFileSync(bodyFile, "utf8"))[1];

const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 800 }, deviceScaleFactor: 1 });
  await page.setContent('<body style="background:#fff;margin:16px"><div id="out"></div></body>');
  await page.addScriptTag({ path: join(worktree, "node_modules/mermaid/dist/mermaid.min.js") });
  const texts = await page.evaluate(async (source) => {
    globalThis.mermaid.initialize({ startOnLoad: false });
    const { svg } = await globalThis.mermaid.render("d", source);
    document.getElementById("out").innerHTML = svg;
    return [...document.querySelectorAll("#out .nodeLabel")].map((node) => node.innerText.replace(/\n/g, " / "));
  }, block);
  await page.locator("#out svg").screenshot({ path: shot });
  console.log(`rendered, ${texts.length} node labels:`);
  for (const text of texts) console.log(`  ${text}`);
} finally {
  await browser.close();
}
