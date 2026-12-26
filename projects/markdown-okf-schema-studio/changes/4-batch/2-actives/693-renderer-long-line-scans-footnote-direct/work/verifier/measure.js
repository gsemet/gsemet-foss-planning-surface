// Verifier, C8: whole render (renderMyst) and the scan alone, one input per process.
// Usage, from a build extract: node --import ./scripts/register-myst-patches.mjs <this> <compiled src> <fillerLines> <warm: same|other> <input index>
const path = require("node:path");

const [srcArg, fillerArg, warm, indexArg] = process.argv.slice(2);
const load = (file) => require(path.join(path.resolve(srcArg), "core/render", file));
let spent = 0;
let calls = 0;
let timed = "";
for (const [file, name] of [["incrementalRender.js", "splitIntoRenderChunks"], ["mystInlineTransforms.js", "normalizeAnchors"]]) {
  const module = load(file);
  const original = module[name];
  module[name] = (...args) => {
    const start = performance.now();
    try {
      return original(...args);
    } finally {
      if (timed === name) {
        spent += performance.now() - start;
        calls += 1;
      }
    }
  };
}
const { renderMyst } = load("mystRenderer.js");

// `fillerLines` lines of filler, half before and half after the middle.
const half = (word) => Array.from({ length: Number(fillerArg) / 2 }, (_, i) => (i % 2 ? "" : `${word} of line ${i}, long enough to fill a page.`));
const around = (middle, word = "Some words") => [...half(word), ...middle, "", ...half(word)].join("\n");
const labels = (block) => around([...Array.from({ length: 8000 }, (_, i) => `(label-${i})=`), block]);
const link = ["", "Use [far] here.", "", "[far]: https://example.org/far"];
const inputs = [
  ["[^ 50 KB", "splitIntoRenderChunks", () => around(["[^".repeat(25_000)])],
  ["[^ 100 KB", "splitIntoRenderChunks", () => around(["[^".repeat(50_000)])],
  [":name: spaces 50 KB", "splitIntoRenderChunks", () => around([`:name: a${" ".repeat(50_000)}b`])],
  [":name: spaces 100 KB", "splitIntoRenderChunks", () => around([`:name: a${" ".repeat(100_000)}b`])],
  ["[ + definition 50 KB", "splitIntoRenderChunks", () => around(["[".repeat(50_000), ...link])],
  ["[ + definition 100 KB", "splitIntoRenderChunks", () => around(["[".repeat(100_000), ...link])],
  ["8000 labels, paragraph", "normalizeAnchors", () => labels("A paragraph.")],
  ["8000 labels, heading", "normalizeAnchors", () => labels("## A heading")],
];

(async () => {
  const [title, scan, source] = inputs[Number(indexArg)];
  await renderMyst(around(["A warm-up line."], warm === "same" ? "Some words" : "Other text"));
  timed = scan;
  const text = source();
  const start = performance.now();
  await renderMyst(text);
  const whole = performance.now() - start;
  console.log(`${title} | lines ${text.split("\n").length} | whole ${whole.toFixed(0)} ms | ${scan} ${spent.toFixed(1)} ms (${calls} call)`);
})();
