// C7: render every Markdown file of docs/, test/, sphinx/, examples/ and skills/ with two builds and
// compare the HTML, the diagnostics and the chunk cuts.
// Usage, from the repository: node --import ./scripts/register-myst-patches.mjs compare-renders.js <repository> <base compiled src> <head compiled src>
const fs = require("node:fs");
const path = require("node:path");

const [repository, baseSrc, headSrc] = process.argv.slice(2).map((value) => path.resolve(value));
const load = (src) => ({
  render: require(path.join(src, "core/render/mystRenderer.js")).renderMyst,
  split: require(path.join(src, "core/render/incrementalRender.js")).splitIntoRenderChunks,
});

function markdownFiles(folder) {
  if (!fs.existsSync(folder)) return [];
  return fs.readdirSync(folder, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(folder, entry.name);
    if (entry.isDirectory()) return entry.name === "node_modules" || entry.name === "out" ? [] : markdownFiles(full);
    return entry.name.endsWith(".md") ? [full] : [];
  });
}

(async () => {
  const base = load(baseSrc);
  const head = load(headSrc);
  const files = ["docs", "test", "sphinx", "examples", "skills"].flatMap((name) => markdownFiles(path.join(repository, name)));
  let chunked = 0;
  let failed = 0;
  const different = [];
  for (const file of files) {
    const source = fs.readFileSync(file, "utf8");
    const chunks = [base.split(source, 1), head.split(source, 1)].map((value) => JSON.stringify(value) ?? "whole");
    if (chunks[0] !== "whole") chunked += 1;
    const renders = [];
    for (const build of [base, head]) {
      try {
        const result = await build.render(source);
        renders.push(JSON.stringify([result.html, result.diagnostics]));
      } catch (error) {
        renders.push(`error: ${error.message}`);
      }
    }
    if (renders[0].startsWith("error:")) failed += 1;
    if (chunks[0] !== chunks[1] || renders[0] !== renders[1]) different.push(path.relative(repository, file));
  }
  console.log(`${files.length} documents rendered by both builds, ${chunked} cut into chunks, ${failed} refused by the base build`);
  console.log(different.length === 0 ? "identical HTML, diagnostics and chunks" : `different:\n${different.join("\n")}`);
  process.exitCode = different.length === 0 && failed === 0 ? 0 : 1;
})();
