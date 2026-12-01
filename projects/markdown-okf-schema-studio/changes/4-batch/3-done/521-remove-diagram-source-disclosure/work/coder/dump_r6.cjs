// Coder probe, round 6: renders the cases of a JSON file {name: [lines]} with the real engine,
// light and dark, and writes each SVG. node <this> <worktree> <cases.json> <out folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");
const [worktree, casesFile, outDir] = process.argv.slice(2);
const requireWt = createRequire(path.join(worktree, "package.json"));
const { build } = requireWt("esbuild");
const { chromium } = requireWt("playwright-core");
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const bundle = path.join(outDir, "engine.js");
  if (!fs.existsSync(bundle)) await build({
    stdin: { contents: "import { renderToString } from '@plantuml/core'; import '@plantuml/core/themes.js'; import '@plantuml/core/openiconic.js'; window.render = renderToString;", resolveDir: worktree },
    outfile: bundle, bundle: true, platform: "browser", target: "es2020", format: "iife", logLevel: "silent",
  });
  const html = path.join(outDir, "engine.html");
  fs.writeFileSync(html, '<!doctype html><meta charset="utf-8"><body><script src="engine.js"></script></body>');
  const cases = JSON.parse(fs.readFileSync(casesFile, "utf8"));
  const browser = await chromium.launch({ args: ["--allow-file-access-from-files"] });
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(html).href);
    for (const dark of [false, true]) for (const [name, lines] of Object.entries(cases)) {
      const r = await page.evaluate(({ lines, dark }) => new Promise((resolve) => {
        const timer = setTimeout(() => resolve({ timeout: true }), 15000);
        try { window.render(lines, (svg) => { clearTimeout(timer); resolve({ svg }); }, (e) => { clearTimeout(timer); resolve({ error: String(e) }); }, { dark }); } catch (e) { resolve({ thrown: String(e) }); }
      }), { lines, dark });
      const label = `${name}_${dark ? "dark" : "light"}`;
      if (r.svg) fs.writeFileSync(path.join(outDir, `${label}.svg`), r.svg);
      console.log("==", label, r.svg ? r.svg.replace(/<svg\b[^>]*>/u, "<svg>").replace(/ (?:font-family|font-size|lengthAdjust|textLength|style|stroke-width|stroke)="[^"]*"/gu, "").slice(0, 900) : JSON.stringify(r).slice(0, 300));
    }
  } finally { await browser.close(); }
})().catch((e) => { console.error(e); process.exit(1); });
