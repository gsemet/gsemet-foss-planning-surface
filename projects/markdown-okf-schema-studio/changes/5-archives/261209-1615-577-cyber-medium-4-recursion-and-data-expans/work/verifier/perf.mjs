// Verifier scratch: median of 20 runs of parseChartSource. usage: node perf.mjs <root> <buildDir> <label>
import { createRequire } from "node:module";
import * as fs from "node:fs";
import * as path from "node:path";
const [root, buildArg, label] = process.argv.slice(2);
const outDir = path.resolve(buildArg);
const require = createRequire(path.join(root, "package.json"));
const { build } = require("esbuild");
fs.mkdirSync(outDir, { recursive: true });
const entry = path.join(outDir, "perfentry.ts");
fs.writeFileSync(entry, `export { parseChartSource } from ${JSON.stringify(path.join(root, "src/core/render/chartData").replace(/\\/g, "/"))};\n`);
const bundle = path.join(outDir, "perf.cjs");
await build({ entryPoints: [entry], outfile: bundle, bundle: true, platform: "node", target: "node20", format: "cjs", logLevel: "error" });
const { parseChartSource } = require(bundle);
const small = fs.readFileSync(path.join(root, "docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/stage/charts/output.vl.json"), "utf8");
const rows = []; for (let i = 0; rows.join(",").length < 1024 * 1024; i += 1) rows.push(JSON.stringify({ k: "row" + i, v: i, w: i * 0.5, tag: "t" + (i % 7) }));
const big = `{"mark":"bar","data":{"values":[${rows.join(",")}]}}`;
const deep = "{" + '"a":'.repeat(0) + `"layer":[${Array.from({ length: 4000 }, (_, i) => `{"mark":"bar","encoding":{"x":{"field":"f${i}","type":"nominal"},"y":{"field":"g${i}","type":"quantitative"}}}`).join(",")}]}`;
let yamlBig = "base: &b {mark: bar}\nlayer: [*b, *b]\ndata:\n  values:\n"; for (let i = 0; yamlBig.length < 1024 * 1024; i += 1) yamlBig += `    - {k: row${i}, v: ${i}, w: ${i * 0.5}}\n`;
const cases = { "small-fixture(422 B)": small, "json-1MiB": big, "json-1MiB-wide-layer": deep, "yaml-1MiB-aliases": yamlBig };
const out = {};
for (const [k, src] of Object.entries(cases)) {
  for (let i = 0; i < 3; i += 1) parseChartSource(src); // warm-up
  const t = [];
  for (let i = 0; i < 20; i += 1) { const s = process.hrtime.bigint(); const r = parseChartSource(src); t.push(Number(process.hrtime.bigint() - s) / 1e6); if (!r.ok) throw new Error(k + ": " + r.error); }
  t.sort((a, b) => a - b); out[k] = { bytes: src.length, medianMs: +((t[9] + t[10]) / 2).toFixed(3) };
}
console.log(label, JSON.stringify(out));
process.exit(0);
