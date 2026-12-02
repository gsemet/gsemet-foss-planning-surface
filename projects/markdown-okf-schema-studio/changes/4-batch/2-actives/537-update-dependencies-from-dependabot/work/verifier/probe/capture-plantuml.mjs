// Verifier probe (CR-537, A8): re-run the PlantUML syntax-error capture of DIAG-032 in a real Chromium page.
// usage: node capture-plantuml.mjs <repoRoot> <fixture.json> <out.json>
import { createRequire } from "node:module";
import fs from "node:fs";
import path from "node:path";
const [root, fixturePath, outPath] = process.argv.slice(2);
const req = createRequire(path.join(root, "package.json"));
const esbuild = req("esbuild");
const { chromium } = req("playwright-core");
const entry = path.join(path.dirname(outPath), `entry-${path.basename(outPath, ".json")}.mjs`);
fs.writeFileSync(entry, `import { renderToString } from "@plantuml/core";
import "@plantuml/core/themes.js";
import "@plantuml/core/openiconic.js";
window.__render = (source, dark) => new Promise((resolve) => {
  const lines = source.split(String.fromCharCode(10));
  let done = false;
  renderToString(lines, (svg) => { if (!done) { done = true; resolve({ svg }); } }, (message) => { if (!done) { done = true; resolve({ error: message }); } }, { dark });
});
`);
const built = await esbuild.build({ entryPoints: [entry], bundle: true, format: "iife", platform: "browser", write: false, absWorkingDir: root, nodePaths: [path.join(root, "node_modules")] });
const code = built.outputFiles[0].text;
const fixture = JSON.parse(fs.readFileSync(fixturePath, "utf8"));
const browser = await chromium.launch();
const page = await browser.newPage();
await page.setContent("<html><body></body></html>");
await page.addScriptTag({ content: code });
const result = [];
for (const entryItem of fixture) {
  const light = await page.evaluate(([s]) => window.__render(s, false), [entryItem.source]);
  const dark = await page.evaluate(([s]) => window.__render(s, true), [entryItem.source]);
  result.push({ name: entryItem.name, light: light.svg ?? `ERROR:${light.error}`, dark: dark.svg ?? `ERROR:${dark.error}` });
}
await browser.close();
let diffs = 0;
for (const [i, r] of result.entries()) {
  const f = fixture[i];
  if (r.light !== f.light || r.dark !== f.dark) { diffs++; console.log("DIFF", i, f.name, r.light === f.light ? "" : "light", r.dark === f.dark ? "" : "dark"); }
}
fs.writeFileSync(outPath, JSON.stringify(result));
console.log(`entries ${fixture.length}, differing ${diffs}`);
