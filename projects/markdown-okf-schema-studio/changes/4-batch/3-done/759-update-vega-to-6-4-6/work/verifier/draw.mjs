// usage: node draw.mjs <worktree> <base folder with node_modules> <out folder>
// Draws charts with the product's own drawing path (src/page/modules/vegaView.ts `drawChart`),
// once with the base Vega packages and once with the head ones, and compares the SVG strings.
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { execFileSync } from "node:child_process";

const [tree, baseDir, out] = process.argv.slice(2).map((p) => path.resolve(p));
const require = createRequire(path.join(tree, "package.json"));
const { build } = require("esbuild");
const slash = (p) => p.replaceAll("\\", "/");

async function bundle(label, root) {
  const outfile = path.join(out, `draw-${label}.cjs`);
  const module = (name) => JSON.stringify(slash(path.join(tree, "src/page/modules", name)));
  const result = await build({
    stdin: {
      contents: `export { drawChart } from ${module("vegaView")};\nexport { chartThemeFrom } from ${module("chartTheme")};`,
      resolveDir: tree,
      loader: "ts",
    },
    outfile,
    bundle: true,
    platform: "browser",
    format: "cjs",
    target: "node20",
    metafile: true,
    logLevel: "silent",
    absWorkingDir: tree,
    plugins: root === tree ? [] : [{ name: "base-vega", setup(b) { b.onResolve({ filter: /^vega(-interpreter|-lite)?$/ }, (args) => args.pluginData ? undefined : b.resolve(args.path, { kind: args.kind, resolveDir: root, pluginData: 1 })); } }],
  });
  const used = new Map();
  for (const input of Object.keys(result.metafile.inputs)) {
    const abs = path.resolve(tree, input);
    const m = /^(.*[\\/]node_modules[\\/](vega[^\\/]*))[\\/]/u.exec(abs);
    if (!m) continue;
    const version = JSON.parse(fs.readFileSync(path.join(m[1], "package.json"), "utf8")).version;
    used.set(m[1], `${m[2]}@${version}${abs.startsWith(root + path.sep + "node_modules") ? "" : " (OUTSIDE " + label + ")"}`);
  }
  console.log(label, "inputs:", [...used.values()].sort().join(" "));
  return outfile;
}

const values = [{ category: "A", amount: 28, g: "x" }, { category: "B", amount: 55, g: "y" }, { category: "C", amount: 43, g: "x" }];
const x = { field: "category", type: "nominal" };
const y = { field: "amount", type: "quantitative" };
const CHARTS = {
  bar: ["vega-lite", { data: { values }, mark: "bar", encoding: { x, y } }],
  groupedBar: ["vega-lite", { data: { values }, mark: "bar", encoding: { x, y, color: { field: "g", type: "nominal" }, xOffset: { field: "g" } } }],
  line: ["vega-lite", { data: { values }, mark: { type: "line", point: true }, encoding: { x, y } }],
  area: ["vega-lite", { data: { values }, mark: "area", encoding: { x: { field: "amount", type: "quantitative" }, y } }],
  arc: ["vega-lite", { data: { values }, mark: "arc", encoding: { theta: y, color: x } }],
  facet: ["vega-lite", { data: { values }, mark: "bar", encoding: { x, y, column: { field: "g", type: "nominal" } } }],
  expr: ["vega-lite", { data: { values }, transform: [{ calculate: "datum.amount * 2", as: "d" }, { filter: "datum.d > 60" }], mark: "point", encoding: { x, y: { field: "d", type: "quantitative" } } }],
  vegaRect: ["vega", {
    width: 120, height: 80,
    data: [{ name: "t", values: [{ k: "a", v: 3 }, { k: "b", v: 7 }] }],
    scales: [
      { name: "x", type: "band", domain: { data: "t", field: "k" }, range: "width", padding: 0.1 },
      { name: "y", domain: { data: "t", field: "v" }, nice: true, range: "height" },
    ],
    axes: [{ orient: "bottom", scale: "x" }, { orient: "left", scale: "y" }],
    marks: [{ type: "rect", from: { data: "t" }, encode: { enter: { x: { scale: "x", field: "k" }, width: { scale: "x", band: 1 }, y: { scale: "y", field: "v" }, y2: { scale: "y", value: 0 } } } }],
  }],
};

const outputs = {};
const DRAW = `const [file, kind, source] = process.argv.slice(1);
const m = require(file);
const theme = m.chartThemeFrom((n) => ({ "--studio-editor-foreground": "#112233", "--studio-textLink-foreground": "#aa5500" })[n] ?? "", "rgb(255, 255, 255)");
m.drawChart(kind, source, theme).then((svg) => process.stdout.write(svg));`;
for (const [label, root] of [["base", baseDir], ["head", tree]]) {
  const file = await bundle(label, root);
  for (const [name, [kind, spec]] of Object.entries(CHARTS)) {
    // one process per chart: the generated ids start from the same counter on both sides
    const svg = execFileSync(process.execPath, ["-e", DRAW, file, kind, JSON.stringify(spec)], { encoding: "utf8", maxBuffer: 1 << 25 });
    fs.writeFileSync(path.join(out, `${name}-${label}.svg`), svg, "utf8");
    (outputs[name] ??= {})[label] = svg;
  }
}

const roles = (svg) => {
  const count = {};
  for (const m of svg.matchAll(/\srole="([^"]*)"/gu)) count[m[1]] = (count[m[1]] ?? 0) + 1;
  return JSON.stringify(count);
};
for (const [name, { base, head }] of Object.entries(outputs)) {
  const dropRole = (s) => s.replaceAll('role="graphics-object group"', 'role="graphics-object"');
  console.log(`\n== ${name}: ${base.length} -> ${head.length} chars; identical=${base === head}; identical once "graphics-object group" reads "graphics-object"=${dropRole(base) === dropRole(head)}; elements ${(base.match(/<[a-z]/gu) ?? []).length} -> ${(head.match(/<[a-z]/gu) ?? []).length}`);
  console.log("  base roles", roles(base));
  console.log("  head roles", roles(head));
}
