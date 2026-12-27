// Verifier: one measure in a fresh process.
// usage: node --import <build>/scripts/register-myst-patches.mjs measure.mjs <build> <render|wiki|cite|plain> <[^|[|key> <characters>
import * as path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const [build, what, unit, size] = process.argv.slice(2);
const require = createRequire(path.join(build, "package.json"));
const n = Number(size);
const line = unit === "key" ? `[@${"a".repeat(n)}\n b]` : unit.repeat(n / unit.length);

const filler = (from, count) => Array.from({ length: count }, (_, index) =>
  index % 2 ? "" : `Paragraph ${from + index} of plain text with a [link](other.md) and some *emphasis*.`).join("\n");

let run;
if (what === "render") {
  const { renderMyst } = require(path.join(build, "out/src/core/render/mystRenderer.js"));
  await renderMyst("# Warm up\n\nSome [[Note]] and [@key] text.\n");
  run = () => renderMyst(`# Title\n\n${filler(0, 128)}\n\n${line}\n\n${filler(200, 128)}\n`);
} else if (what === "wiki") {
  const { expandWikiLinks } = require(path.join(build, "out/src/core/render/mystInlineTransforms.js"));
  run = () => expandWikiLinks({ type: "paragraph", children: [{ type: "text", value: line }] });
} else {
  const MarkdownIt = require("markdown-it");
  const parser = new MarkdownIt();
  if (what === "cite") {
    // The ES module form, which the load hook of the build patches.
    const entry = pathToFileURL(path.join(path.dirname(require.resolve("markdown-it/package.json")), "../markdown-it-myst/dist/index.js"));
    const { citationsPlugin } = await import(entry.href);
    parser.use(citationsPlugin);
  }
  parser.parse("warm [@key] up", {});
  run = () => parser.parse(line, {});
}
const start = performance.now();
await run();
console.log((performance.now() - start).toFixed(1));
