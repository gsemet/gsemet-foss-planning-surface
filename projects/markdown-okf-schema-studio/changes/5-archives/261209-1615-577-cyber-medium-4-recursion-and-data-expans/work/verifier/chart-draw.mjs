// Verifier scratch: what the chart page code (drawChart) does with a spec, from the sources of ROOT.
// usage: node chart-draw.mjs <root> <outDir>   (each case in a child-safe order; hangs need an outer timeout)
import { createRequire } from "node:module";
import * as fs from "node:fs";
import * as path from "node:path";
const [root, outArg, only] = process.argv.slice(2);
const outDir = path.resolve(outArg);
const require = createRequire(path.join(root, "package.json"));
const { build } = require("esbuild");
fs.mkdirSync(outDir, { recursive: true });
const entry = path.join(outDir, "entry.ts");
const r = (p) => JSON.stringify(path.join(root, p).replace(/\\/g, "/"));
fs.writeFileSync(entry, `export { drawChart } from ${r("src/page/modules/vegaView")};\nexport { chartThemeFrom } from ${r("src/page/modules/chartTheme")};\nexport { parseChartSource, chartDataUrls } from ${r("src/core/render/chartData")};\n`);
const bundle = path.join(outDir, "bundle.mjs");
await build({ entryPoints: [entry], outfile: bundle, bundle: true, platform: "node", target: "node22", format: "esm", logLevel: "error", external: ["canvas"], banner: { js: "import { createRequire as __cr } from \"node:module\"; const require = __cr(import.meta.url);" } });
const lib = await import("node:url").then((u) => import(u.pathToFileURL(bundle).href));
const theme = lib.chartThemeFrom(() => "", "#ffffff");
const files = { files: { "d.csv": "k,v\na,1\nb,2\n" }, errors: {} };
const cases = {
  "single-loop": "a: &a\n  b: *a\n",
  "single-loop-data": "a: &a\n  b: *a\ndata: {url: d.csv}\nmark: bar\n",
  "single-loop-flow": "a: &a {b: *a}\n",
  "single-loop-flow-data": "a: &a {b: *a}\ndata: {url: d.csv}\nmark: bar\n",
  "multi-loop": "a: &a {b: *a, c: *a}\n",
};
for (const [name, src] of Object.entries(cases)) {
  if (only && only !== name) continue;
  const p = lib.parseChartSource(src);
  const out = { name, parse: p.ok ? "ok" : p.error };
  if (p.ok) {
    const t = Date.now();
    out.urls = lib.chartDataUrls(p.spec); out.urlsMs = Date.now() - t;
    try { const svg = await lib.drawChart("vega-lite", src, theme, p.ok ? files : {}); out.draw = "svg " + svg.length + " chars"; }
    catch (e) { out.draw = "rejects: " + String(e && e.message).slice(0, 300); }
  }
  console.log(JSON.stringify(out));
}
fs.rmSync(bundle, { force: true }); fs.rmSync(entry, { force: true });
process.exit(0);
