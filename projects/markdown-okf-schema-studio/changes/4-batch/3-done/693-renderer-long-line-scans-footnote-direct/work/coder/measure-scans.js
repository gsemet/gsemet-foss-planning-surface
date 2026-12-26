// C8: time of the whole render, and of the scan inside it, for one long line or one run of labels in a
// 514-line document (518 with the link definition, 8,514 with the labels). One render per input, after
// one warm-up render.
// Usage, from the repository: node --import ./scripts/register-myst-patches.mjs measure-scans.js <compiled src>
const path = require("node:path");

const src = path.resolve(process.argv[2]);
const load = (file) => require(path.join(src, "core/render", file));
let spent = 0;
let timed = "";
for (const [file, name] of [["incrementalRender.js", "splitIntoRenderChunks"], ["mystInlineTransforms.js", "normalizeAnchors"]]) {
  const module = load(file);
  const original = module[name];
  module[name] = (...args) => {
    const start = performance.now();
    try {
      return original(...args);
    } finally {
      if (timed === name) spent += performance.now() - start;
    }
  };
}
const { renderMyst } = load("mystRenderer.js");

const filler = Array.from({ length: 128 }, (_, index) => [`Some words of line ${index}, long enough to fill a page.`, ""]).flat();
const around = (middle) => [...filler, ...middle, "", ...filler].join("\n");
const labels = (block) => around([...Array.from({ length: 8000 }, (_, index) => `(label-${index})=`), block]);
const inputs = [
  ["[^ 50 KB", "splitIntoRenderChunks", around(["[^".repeat(25_000)])],
  ["[^ 100 KB", "splitIntoRenderChunks", around(["[^".repeat(50_000)])],
  [":name: and spaces 50 KB", "splitIntoRenderChunks", around([`:name: a${" ".repeat(50_000)}b`])],
  [":name: and spaces 100 KB", "splitIntoRenderChunks", around([`:name: a${" ".repeat(100_000)}b`])],
  ["[ with a link definition 50 KB", "splitIntoRenderChunks", around(["[".repeat(50_000), "", "Use [far] here.", "", "[far]: https://example.org/far"])],
  ["[ with a link definition 100 KB", "splitIntoRenderChunks", around(["[".repeat(100_000), "", "Use [far] here.", "", "[far]: https://example.org/far"])],
  ["8000 labels before a paragraph", "normalizeAnchors", labels("A paragraph.")],
  ["8000 labels before a heading", "normalizeAnchors", labels("## A heading")],
];

(async () => {
  await renderMyst(around(["A warm-up line."]));
  for (const [title, scan, source] of inputs) {
    timed = scan;
    spent = 0;
    const start = performance.now();
    await renderMyst(source);
    const whole = performance.now() - start;
    console.log(`${title}\twhole render ${(whole / 1000).toFixed(2)} s\t${scan} ${spent < 1000 ? `${spent.toFixed(0)} ms` : `${(spent / 1000).toFixed(2)} s`}`);
  }
})();
