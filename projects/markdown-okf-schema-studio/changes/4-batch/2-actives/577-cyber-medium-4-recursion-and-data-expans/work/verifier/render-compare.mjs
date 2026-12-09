// Verifier scratch: render a fixed set of documents with the real flow (renderPreviewDocument then
// buildPreviewWebviewHtml) from the sources of ROOT, write normalized pages to OUT.
// usage: node render-compare.mjs <root> <outDir> [group]
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";
import * as crypto from "node:crypto";

const [root, outDirArg, groupArg, onlyArg] = process.argv.slice(2);
const outDir = path.resolve(outDirArg);
const require = createRequire(path.join(root, "package.json"));
const { build } = require("esbuild");
const { mystPatchPlugin } = await import(pathToFileURL(path.join(root, "scripts/myst-patches.mjs")).href);

fs.mkdirSync(outDir, { recursive: true });
const entry = path.join(outDir, "entry.ts");
const r = (p) => JSON.stringify(path.join(root, p).replace(/\\/g, "/"));
fs.writeFileSync(entry, `
export { renderPreviewDocument } from ${r("src/core/render/renderPipeline")};
export { buildPreviewWebviewHtml } from ${r("src/session/webview")};
export { createNodeFileSystem } from ${r("src/node-services/nodeFileSystem")};
export { fakeAssetResolver } from ${r("test/shared/fakeAssets")};
`);
const bundle = path.join(outDir, "bundle.cjs");
await build({ entryPoints: [entry], outfile: bundle, bundle: true, platform: "node", target: "node20", format: "cjs", plugins: [mystPatchPlugin], logLevel: "error", alias: { "js-yaml": path.join(root, "scripts/js-yaml-shim.mjs") } });
const lib = require(bundle);

const dir = path.join(os.tmpdir(), "verify577-cases");
fs.rmSync(dir, { recursive: true, force: true });
fs.mkdirSync(dir, { recursive: true });

const svgNest = (n) => "```svg\n<svg>" + "<g>".repeat(n) + "<text>x</text>" + "</g>".repeat(n) + "</svg>\n```\n";
const ctxNest = (n) => "<ctx-x>\n".repeat(n) + "body\n" + "</ctx-x>\n".repeat(n);
const read = (p) => fs.readFileSync(path.join(root, p), "utf8");
fs.writeFileSync(path.join(dir, "d.csv"), "k,v\na,1\nb,2\n");
fs.writeFileSync(path.join(dir, "d.json"), JSON.stringify([{ k: "a", v: 1 }, { k: "b", v: 2 }]));
fs.writeFileSync(path.join(dir, "rows.json"), JSON.stringify({ values: [{ k: "a", v: 1 }] }));
fs.writeFileSync(path.join(dir, "a.json"), JSON.stringify({ data: [{ url: "a.json" }, { url: "a.json" }] }));
fs.writeFileSync(path.join(dir, "rowsdata.json"), JSON.stringify([{ k: "a", v: 1, data: { url: "other.json" } }]));
fs.writeFileSync(path.join(dir, "output.vl.json"), read("docs/demo-video/clips/diagram-files-mermaid-plantuml-vega/stage/charts/output.vl.json"));
fs.writeFileSync(path.join(dir, "bars.vl.json"), read("test/visual/fixtures/diagram-files/bars.vl.json"));
fs.writeFileSync(path.join(dir, "broken.vl.json"), read("test/visual/fixtures/diagram-files/broken.vl.json"));

const cases = { svg: {}, ctx: {}, chart: {}, fixtures: {}, loop: {}, extra: {} };
for (const n of [10, 254, 255, 300]) cases.svg[`svg-${n}`] = svgNest(n);
for (const n of [3, 50, 254, 255, 256]) cases.ctx[`ctx-${n}`] = ctxNest(n);
cases.chart["yaml-anchor"] = "```vega-lite\nbase: &b {mark: bar}\nlayer: [*b, *b]\ndata: {values: [{x: 1}]}\n```\n";
cases.chart["json-csv-json"] = "```vega-lite\n{\"data\": {\"url\": \"d.csv\"}, \"mark\": \"bar\"}\n```\n\n```vega-lite\n{\"data\": {\"url\": \"d.json\"}, \"mark\": \"bar\"}\n```\n\n```vega-lite\n{\"data\": {\"url\": \"rows.json\"}, \"mark\": \"bar\"}\n```\n";
cases.chart["yaml-data-url"] = "```vega-lite\ndata:\n  url: d.csv\nmark: bar\nlayer:\n  - data: {url: d.json}\n    mark: line\n```\n";
cases.chart["inline-values"] = "```vega-lite\n{\"data\": {\"values\": [{\"a\": 1, \"data\": {\"url\": \"d.csv\"}}]}, \"mark\": \"bar\"}\n```\n";
cases.chart["missing-file"] = "```vega-lite\n{\"data\": {\"url\": \"nope.csv\"}, \"mark\": \"bar\"}\n```\n";
cases.chart["vega"] = "```vega\n{\"data\": [{\"name\": \"t\", \"url\": \"d.json\"}], \"marks\": []}\n```\n";
cases.fixtures["image-vl"] = "![a](output.vl.json)\n\n![b](bars.vl.json)\n\n![c](broken.vl.json)\n";
cases.fixtures["charts-doc"] = null; // file in root
cases.fixtures["readme"] = null;
const svgFiles = ["docs/demo-video/clips/figure-editor/stage/harbour-light.svg", "images/how-we-ship/release-steps.svg", "images/how-we-test/test-levels.svg", "images/logo.svg", "sphinx/_static/favicon.svg", "test/visual/external-img/depot-graph.svg", "test/visual/external-img/fleet-loop.svg", "test/integration/fixtures/markdown-logo.svg", "test/integration/fixtures/acceptance/trust-security/diagram.svg"];
for (const f of svgFiles) {
  const t = read(f);
  cases.fixtures["svg-fence-" + path.basename(f)] = "```svg\n" + t + "\n```\n";
}
// self-referencing / owner-accepted cases: recorded, not compared
cases.loop["single-loop"] = "```vega-lite\na: &a\n  b: *a\n```\n";
cases.loop["single-loop-data"] = "```vega-lite\na: &a\n  b: *a\ndata: {url: d.csv}\nmark: bar\n```\n";
cases.loop["single-loop-flow"] = "```vega-lite\na: &a {b: *a}\n```\n";
cases.loop["single-loop-flow-data"] = "```vega-lite\na: &a {b: *a}\ndata: {url: d.csv}\nmark: bar\n```\n";
cases.loop["multi-loop"] = "```vega-lite\na: &a {b: *a, c: *a}\n```\n";
cases.extra["rows-data-url"] = "```vega-lite\n{\"data\": {\"url\": \"rowsdata.json\"}, \"mark\": \"bar\"}\n```\n";
cases.extra["rows-data-url-read"] = "```vega-lite\n{\"data\": {\"url\": \"rowsdata.json\"}, \"layer\": [{\"data\": {\"url\": \"d.csv\"}}], \"mark\": \"bar\"}\n```\n";
cases.extra["self-naming-json"] = "```vega-lite\n{\"data\": {\"url\": \"a.json\"}, \"mark\": \"bar\"}\n```\n";
cases.extra["svg-20000"] = svgNest(20000);
cases.extra["ctx-4000"] = ctxNest(4000);
cases.extra["svg-2000"] = svgNest(2000);
cases.extra["svg-script-deep"] = "```svg\n<svg>" + "<g>".repeat(150) + "<script>alert(1)</script><rect id=\"deep\"/>" + "</g>".repeat(150) + "<rect fill=\"url(#deep)\"/></svg>\n```\n";
// raw HTML table in a block (touched helper): nested + table
cases.extra["raw-table"] = "<div>\n<table><tr><td>x</td></tr></table>\n</div>\n\n<div><div><p>no table</p></div></div>\n\n<ctx-x>\n<table><tr><td>y</td></tr></table>\n</ctx-x>\n";

const groups = groupArg ? [groupArg] : Object.keys(cases);
const summary = {};
const fixtureFiles = { "charts-doc": "docs/user/charts.md", readme: "README.md" };
for (const g of groups) {
  for (const [name, markdown] of Object.entries(cases[g]).filter(([n]) => !onlyArg || n === onlyArg)) {
    let documentPath, text, workspaceRoot;
    if (markdown === null) {
      documentPath = path.join(root, fixtureFiles[name]); text = read(fixtureFiles[name]); workspaceRoot = root;
    } else {
      documentPath = path.join(dir, name + ".md"); text = markdown; workspaceRoot = dir;
      fs.writeFileSync(documentPath, text);
    }
    const started = Date.now();
    let record;
    try {
      const rendered = await Promise.race([
        lib.renderPreviewDocument({ files: lib.createNodeFileSystem(), document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => text }, workspaceRoot, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin" }),
        new Promise((_, rej) => setTimeout(() => rej(new Error("TIMEOUT 60s")), 60000)),
      ]);
      const assets = lib.fakeAssetResolver({ cspSource: "vscode-webview://csp", url: (p) => `webview:/${p}`, extensionRoot: workspaceRoot });
      const built = await lib.buildPreviewWebviewHtml(lib.createNodeFileSystem(), rendered.html, workspaceRoot, assets, undefined, undefined, undefined, undefined, true, [], "builtin");
      let html = built.html;
      const nonce = /'nonce-([^']+)'/u.exec(html)?.[1];
      if (nonce) html = html.split(nonce).join("NONCE");
      const norm = (s) => s.split(root.replace(/\\/g, "/")).join("<ROOT>").split(root).join("<ROOT>").split(dir.replace(/\\/g, "/")).join("<CASES>").split(dir).join("<CASES>");
      html = norm(html);
      const diags = norm(JSON.stringify([...(rendered.diagnostics ?? []), ...(built.diagnostics ?? [])]));
      const sha = crypto.createHash("sha256").update(html).digest("hex");
      const dsha = crypto.createHash("sha256").update(diags).digest("hex");
      fs.writeFileSync(path.join(outDir, name + ".html"), html);
      fs.writeFileSync(path.join(outDir, name + ".diag.json"), diags);
      record = { ok: true, ms: Date.now() - started, len: html.length, sha: sha.slice(0, 16), dsha: dsha.slice(0, 16), diagnostics: JSON.parse(diags).map((d) => d.code + ": " + String(d.message).slice(0, 100)) };
    } catch (e) {
      record = { ok: false, ms: Date.now() - started, error: String(e && e.message || e).slice(0, 200) };
    }
    summary[name] = record;
    console.log(name, JSON.stringify(record).slice(0, 400));
  }
}
fs.writeFileSync(path.join(outDir, "summary.json"), JSON.stringify(summary, null, 1));
fs.rmSync(dir, { recursive: true, force: true });
fs.rmSync(bundle, { force: true });
process.exit(0);
