// Coder probe, round 7: renders named cases with the real engine, light and dark, and prints the texts each
// picture draws, plus the verdict of each matcher module given with --match (comma separated).
// node <this> <worktree> <cases module (exports [{name, expect, lines}])> <out folder> --match a.cjs,b.cjs
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");
const [worktree, casesModule, outDir] = process.argv.slice(2);
const arg = (name) => { const i = process.argv.indexOf(name); return i > 0 ? process.argv[i + 1] : undefined; };
const matchers = (arg("--match") ?? "").split(",").filter(Boolean).map((m) => [path.basename(m), require(path.resolve(m))]);
const requireWt = createRequire(path.join(worktree, "package.json"));
const { build } = requireWt("esbuild");
const { chromium } = requireWt("playwright-core");
const texts = (svg) => Array.from(svg.matchAll(/<text\b[^>]*>([^<]*)<\/text>/gu), (m) => m[1]).join(" | ");
(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const bundle = path.join(outDir, "engine.js");
  if (!fs.existsSync(bundle)) await build({
    stdin: { contents: "import { renderToString } from '@plantuml/core'; import '@plantuml/core/themes.js'; import '@plantuml/core/openiconic.js'; window.render = renderToString;", resolveDir: worktree },
    outfile: bundle, bundle: true, platform: "browser", target: "es2020", format: "iife", logLevel: "silent",
  });
  const html = path.join(outDir, "engine.html");
  fs.writeFileSync(html, '<!doctype html><meta charset="utf-8"><body><script src="engine.js"></script></body>');
  const cases = require(path.resolve(casesModule));
  const browser = await chromium.launch();
  const wrong = Object.fromEntries(matchers.map(([n]) => [n, 0]));
  let total = 0;
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(html).href);
    for (const c of cases) for (const dark of [false, true]) {
      const r = await page.evaluate(({ lines, dark }) => new Promise((resolve) => {
        const timer = setTimeout(() => resolve({ timeout: true }), 15000);
        try { window.render(lines, (svg) => { clearTimeout(timer); resolve({ svg }); }, (e) => { clearTimeout(timer); resolve({ error: String(e) }); }, { dark }); } catch (e) { resolve({ thrown: String(e) }); }
      }), { lines: c.lines, dark });
      total += 1;
      const source = c.lines.join("\n");
      const verdicts = matchers.map(([n, m]) => {
        if (!r.svg) return `${n}=n/a`;
        const got = m(r.svg, source) ? "error" : "rendered";
        if (c.expect && got !== c.expect) wrong[n] += 1;
        return `${n}=${got}${c.expect && got !== c.expect ? "(WRONG)" : ""}`;
      }).join(" ");
      console.log(`== ${c.name} [${dark ? "dark" : "light"}] expect=${c.expect ?? "?"} ${verdicts}`);
      console.log(`   ${r.svg ? texts(r.svg).slice(0, 300) : JSON.stringify(r).slice(0, 300)}`);
    }
  } finally { await browser.close(); }
  console.log("renders:", total, "wrong:", JSON.stringify(wrong));
})().catch((e) => { console.error(e); process.exit(1); });
