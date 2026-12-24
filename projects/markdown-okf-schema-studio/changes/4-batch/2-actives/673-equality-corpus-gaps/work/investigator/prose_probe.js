// Read-only probe of CR-673: which paragraphs of the two shipped documents each PROSE variant picks, and
// the path (delta or full) of each of the nine edits. Bundles the worktree's chunk cut in memory with the
// esbuild of another checkout; writes nothing.
//   node prose_probe.js <worktree> <checkout with node_modules>
const fs = require("node:fs");
const path = require("node:path");

const [worktree, modules] = process.argv.slice(2);
const esbuild = require(path.join(modules, "node_modules", "esbuild"));

const bundled = esbuild.buildSync({
  stdin: {
    contents: 'export { splitIntoRenderChunks } from "./src/core/render/incrementalRender";',
    resolveDir: worktree,
    loader: "ts",
  },
  bundle: true, write: false, platform: "node", format: "cjs", logLevel: "error",
  nodePaths: [path.join(modules, "node_modules")],
});
const loaded = { exports: {} };
new Function("module", "exports", "require", "__dirname", "__filename", bundled.outputFiles[0].text)(
  loaded, loaded.exports, require, worktree, path.join(worktree, "probe.js"));
const { splitIntoRenderChunks } = loaded.exports;

const strip = (text) => text.replace(/^---\r?\n[\s\S]*?\r?\n---[ \t]*(?:\r?\n|$)/u, "");
const isChunked = (text) => {
  const body = strip(text);
  return splitIntoRenderChunks(body, text.slice(0, text.length - body.length).split("\n").length) !== undefined;
};

const VARIANTS = {
  "base": /^[A-Za-z][A-Za-z ,.'-]{50,}$/u,
  "widened (decision 1)": /^[A-Za-z][A-Za-z ,.'\n:;()"-]{50,}$/u,
};

for (const file of ["docs/how-we-test.md", "docs/user/review-comments.md"]) {
  const source = fs.readFileSync(path.join(worktree, file), "utf8").replace(/\r\n/gu, "\n");
  const parts = source.split("\n\n");
  console.log(`== ${file}: ${source.length} chars, ${parts.length} parts, chunked: ${isChunked(source)}`);
  for (const [name, regex] of Object.entries(VARIANTS)) {
    const prose = parts.flatMap((part, index) => regex.test(part) ? [index] : []);
    console.log(`  ${name}: ${prose.length} paragraphs: ${prose.join(" ")}`);
    if (prose.length === 0) continue;
    const picks = { first: prose[0], middle: prose[Math.floor(prose.length / 2)], last: prose[prose.length - 1] };
    for (const [place, index] of Object.entries(picks)) {
      const edits = {
        "replace a word": parts.map((part, i) => i === index ? part.replace(/\b[a-z]{4,}\b/u, "changed") : part),
        "insert a block": parts.map((part, i) => i === index ? `${part}\n\nAn inserted paragraph.` : part),
        "delete a block": parts.filter((_part, i) => i !== index),
      };
      console.log(`    ${place} = part ${index}: ${JSON.stringify(parts[index].slice(0, 110))}${parts[index].length > 110 ? " ..." : ""}`);
      for (const [edit, edited] of Object.entries(edits)) {
        const after = edited.join("\n\n");
        console.log(`      ${edit}: changed ${after !== source}, path ${isChunked(source) && isChunked(after) ? "incremental" : "full"}`);
      }
    }
  }
}
