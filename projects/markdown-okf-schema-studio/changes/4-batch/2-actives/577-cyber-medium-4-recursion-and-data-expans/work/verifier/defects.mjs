// Verifier scratch: the five defects of 03-change-spec "The defects, reproduced", one case per process.
// usage: node defects.mjs <root> <buildDir> <case>
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import * as fs from "node:fs";
import * as path from "node:path";
const [root, buildArg, name] = process.argv.slice(2);
const outDir = path.resolve(buildArg);
const require = createRequire(path.join(root, "package.json"));
const { build } = require("esbuild");
const { mystPatchPlugin } = await import(pathToFileURL(path.join(root, "scripts/myst-patches.mjs")).href);
fs.mkdirSync(outDir, { recursive: true });
const bundle = path.join(outDir, "defects.cjs");
if (!fs.existsSync(bundle)) {
  const entry = path.join(outDir, "entry.ts");
  const r = (p) => JSON.stringify(path.join(root, p).replace(/\\/g, "/"));
  fs.writeFileSync(entry, `export * from ${r("src/core/render/chartData")};\nexport * from ${r("src/core/render/chartInline")};\nexport { sanitizeSvg } from ${r("src/core/security/svgSanitizer")};\nexport { repairGroupedContextTagHtml } from ${r("src/core/render/mystContextTags")};\nexport { loadEngine } from ${r("src/core/render/mystEngine")};\n`);
  await build({ entryPoints: [entry], outfile: bundle, bundle: true, platform: "node", target: "node20", format: "cjs", plugins: [mystPatchPlugin], logLevel: "error", alias: { "js-yaml": path.join(root, "scripts/js-yaml-shim.mjs") } });
}
const lib = require(bundle);
const t0 = Date.now();
const done = (what) => { console.log(`${name}: ${what} (${Date.now() - t0} ms)`); process.exit(0); };
const nest = (n) => "<ctx-x>\n".repeat(n) + "body\n" + "</ctx-x>\n".repeat(n);
const m = /^(\w+?)(?:-(\d+))?$/.exec(name);
const n = Number(m[2] ?? 0);
try {
  switch (m[1]) {
    case "parseCycle": { const p = lib.parseChartSource("a: &a\n  b: *a\n  c: *a\n"); done(p.ok ? `ok:true, spec.a.b===spec.a ${p.spec.a.b === p.spec.a}` : "ok:false " + p.error); break; }
    case "urlsCycle": { const o = {}; const spec = { a: o }; o.b = o; o.c = o; spec.data = { url: "x.csv" }; const u = lib.chartDataUrls(spec); done("urls " + JSON.stringify(u)); break; }
    case "urlsYamlCycle": { const o = {}; o.b = o; o.c = o; o.d = o; o.e = o; const spec = { a: o, data: { url: "x.csv" } }; done("urls " + JSON.stringify(lib.chartDataUrls(spec))); break; }
    case "inlineSelf": { const f = '{"data":[{"url":"a.json"},{"url":"a.json"},{"url":"a.json"},{"url":"a.json"}]}'; const out = lib.inlineChartFiles({ data: { url: "a.json" } }, { files: { "a.json": f }, errors: {} }); done("returned, values entries " + (out.data.values?.length ?? "none")); break; }
    case "rowsNotRead": { const out = lib.inlineChartFiles({ data: { url: "r.json" } }, { files: { "r.json": JSON.stringify([{ k: 1, data: { url: "other.json" } }]) }, errors: {} }); done(JSON.stringify(out)); break; }
    case "rowsRead": { const out = lib.inlineChartFiles({ data: { url: "r.json" } }, { files: { "r.json": JSON.stringify([{ k: 1, data: { url: "o.json" } }]), "o.json": "[1,2]" }, errors: {} }); done(JSON.stringify(out)); break; }
    case "authorValues": { const out = lib.inlineChartFiles({ data: { values: [{ data: { url: "o.json" } }] } }, { files: { "o.json": "[1,2]" }, errors: {} }); done(JSON.stringify(out)); break; }
    case "svg": { const out = lib.sanitizeSvg("<svg>" + "<g>".repeat(n) + "</g>".repeat(n) + "</svg>", "p-"); done("returned " + typeof out); break; }
    case "ctx": {
      const { mystParse } = await lib.loadEngine(); let calls = 0;
      const counting = (...a) => { calls += 1; return mystParse(...a); };
      const root0 = { type: "root", children: [{ type: "html", value: nest(n).trimEnd(), position: { start: { line: 1 }, end: { line: 2 * n + 1 } } }] };
      lib.repairGroupedContextTagHtml(root0, counting); done(`returned, ${calls} parses`); break; }
  }
} catch (e) { done("THROWS " + String(e && e.name) + ": " + String(e && e.message).slice(0, 100)); }
