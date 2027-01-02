// Verifier probe. Runs the head's esbuild.mjs with esbuild's build() wrapped to record every bundled
// input, then the embed package's script the same way. Usage, from the worktree root:
//   node <this file> write        writes the wrapped copies under out/verifier/ (ignored by git)
//   node out/verifier/esbuild.mjs ; node out/verifier/embed-package.mjs
//   node <this file> report       prints which audited packages reach a bundle
const fs = require("node:fs");
const path = require("node:path");
const out = path.resolve("out/verifier");

if (process.argv[2] === "write") {
  fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, "wrap.mjs"), `
import * as esbuild from "esbuild";
import { appendFileSync } from "node:fs";
export async function build(options) {
  const result = await esbuild.build({ ...options, metafile: true });
  appendFileSync(${JSON.stringify(path.join(out, "inputs.log"))}, Object.keys(result.metafile.inputs).map((input) => (options.outfile ?? options.outdir ?? String(options.entryPoints)) + "\\t" + input).join("\\n") + "\\n");
  return result;
}
`);
  for (const name of ["esbuild.mjs", "scripts/embed-package.mjs"]) {
    let text = fs.readFileSync(name, "utf8").replace(/\r\n/g, "\n");
    text = text.replace(/from "\.\/(scripts\/)?/g, (m, scripts) => `from "../../scripts/`);
    text = text.replaceAll('new URL("./scripts/', 'new URL("../../scripts/');
    text = text.replace('import { build } from "esbuild";', 'import { build } from "./wrap.mjs";');
    if (name.startsWith("scripts/")) text = text.replace('fileURLToPath(new URL("../", import.meta.url))', JSON.stringify(path.resolve(".") + path.sep));
    fs.writeFileSync(path.join(out, path.basename(name)), text);
  }
} else {
  const lines = fs.readFileSync(path.join(out, "inputs.log"), "utf8").split("\n").filter(Boolean);
  const bundles = new Set(lines.map((line) => line.split("\t")[0]));
  console.log("bundles recorded:", [...bundles].join(", "));
  const audited = {
    "nanoid (any copy)": /node_modules\/nanoid\/|\/node_modules\/nanoid\//,
    "lodash-es under langium": /node_modules\/langium\/node_modules\/lodash-es\//,
    "langium (3.x root)": /^node_modules\/langium\//,
    "minimatch": /node_modules\/minimatch\//,
    "katex under mermaid-to-excalidraw": /mermaid-to-excalidraw\/node_modules\/katex\//,
    "@excalidraw/mermaid-to-excalidraw": /node_modules\/@excalidraw\/mermaid-to-excalidraw\//,
    "@mermaid-js/parser (root, 0.6.x)": /^node_modules\/@mermaid-js\/parser\//,
  };
  for (const [name, pattern] of Object.entries(audited)) {
    const hits = lines.filter((line) => pattern.test(line.split("\t")[1]));
    console.log(`${name}: ${hits.length} input(s)`);
    for (const hit of name.startsWith("nanoid") ? hits : hits.slice(0, 3)) console.log("   ", hit.replace(/\t/, "  <-  "));
  }
}
