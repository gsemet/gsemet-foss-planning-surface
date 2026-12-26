// CR-687 C9. Run from the repository root:
//   node --import ./scripts/register-myst-patches.mjs <this file> <compiled src directory>
// Times are medians of the listed runs, in milliseconds, on one machine; nothing fails on a time.
import { createRequire } from "node:module";
import path from "node:path";

const src = path.resolve(process.argv[2]);
const require = createRequire(path.join(src, "x.js"));
const load = (name) => require(path.join(src, "core", name));
const { BoundedCache } = load("render/boundedCache.js");
const highlight = load("render/highlight.js");
const incremental = load("render/incrementalRender.js");
const { renderMyst } = load("render/mystRenderer.js");
const { blankRunsMarker } = load("render/renderPipeline.js");
const sanitize = load("security/incrementalSanitize.js");
const { createPreviewResourcePolicy } = load("security/resource-policy.js");

const caches = new Set();
const set = BoundedCache.prototype.set;
BoundedCache.prototype.set = function (...args) {
  caches.add(this);
  return set.apply(this, args);
};

const context = {
  outputRoot: "/workspace",
  policy: createPreviewResourcePolicy({
    realpath: async (target) => target,
    stat: async () => ({ kind: "other", size: 0 }),
    readFile: async () => new Uint8Array(),
    caseInsensitivePaths: false,
  }, "/workspace", "/workspace", false),
  nonce: "test-nonce",
  sourceMapping: { sourceFile: "/workspace/doc.md", documentId: "doc-1" },
  resolveResource: () => undefined,
  resolveNavigation: (request) => ({ kind: "deferred", value: request }),
};

/** One section of 112 lines: prose, a list, a table, a code block and a note. */
function section(index, word) {
  const lines = [`## Section ${index}`, ""];
  for (let p = 0; p < 24; p += 1) {
    lines.push(`Paragraph ${p} of section ${index} has **bold** text, \`inline code\` and a [link](https://example.org/${index}/${p}).`,
      `It goes on about the ${p === 12 ? word : "thing"} under discussion, with a few more words to read.`, "");
  }
  for (let i = 0; i < 8; i += 1) lines.push(`- item ${i} of section ${index}`);
  lines.push("", "| Name | Value |", "| --- | --- |");
  for (let i = 0; i < 8; i += 1) lines.push(`| key ${i} | ${index * 10 + i} |`);
  lines.push("", "```python", `def function_${index}(value):`, `    return value + ${index}`, "```", "");
  lines.push(":::{note}", `A note of section ${index}.`, ":::", "");
  while (lines.length < 112) lines.push("");
  return `${lines.join("\n")}\n`;
}

const documentOf = (count, edited = "thing") =>
  Array.from({ length: count }, (_, index) => section(index, index === Math.floor(count / 2) ? edited : "thing")).join("");

const median = (values) => [...values].sort((a, b) => a - b)[Math.floor(values.length / 2)];
const ms = (value) => Math.round(value * 10) / 10;

async function timed(run) {
  const start = performance.now();
  const value = await run();
  return { value, time: performance.now() - start };
}

function clear() {
  incremental.clearIncrementalRenderCache();
  sanitize.clearIncrementalSanitizeCache();
  highlight.clearHighlightCache();
}

const sanitizePass = (rendered, source) => {
  const result = sanitize.rewriteSphinxHtmlChunks(rendered.htmlChunks, blankRunsMarker(source), context);
  if (!result?.parts) throw new Error("the pass fell back");
};

async function edit(count) {
  clear();
  const base = documentOf(count);
  const chunks = incremental.splitIntoRenderChunks(base, 1)?.length;
  const first = await renderMyst(base);
  sanitizePass(first, base);
  const held = [...caches].map((cache) => `${cache.maxEntries}/${cache.maxCost}: ${cache.size} entries, ${cache.totalCost} characters`);
  const renders = [];
  const passes = [];
  for (let i = 0; i < 7; i += 1) {
    const source = documentOf(count, `word${i}`);
    const render = await timed(() => renderMyst(source));
    renders.push(render.time);
    passes.push((await timed(() => sanitizePass(render.value, source))).time);
  }
  console.log(`one-word edit in the middle, ${count} sections (${chunks} chunks, ${base.split("\n").length - 1} lines, ${base.length} characters): ` +
    `render ${ms(median(renders))} ms, sanitize ${ms(median(passes))} ms (7 edits)`);
  console.log(`  all render samples: ${renders.map(ms).join(" ")}`);
  console.log(`  all sanitize samples: ${passes.map(ms).join(" ")}`);
  console.log(`  caches after the first render and pass of the document:\n    ${held.join("\n    ")}`);
}

async function codeBlocks(count) {
  clear();
  const blocks = Array.from({ length: count }, (_, i) => `\`\`\`python\ndef f_${i}(value):\n    return value + ${i}\n\`\`\`\n`);
  const source = [...blocks, "A note.[^one]", "", "[^one]: The note."].join("\n");
  await renderMyst(source);
  const highlighter = highlight.getHighlighter();
  const tokenize = highlighter.codeToTokensWithThemes;
  let runs = 0;
  highlighter.codeToTokensWithThemes = (...args) => {
    runs += 1;
    return tokenize.apply(highlighter, args);
  };
  const times = [];
  for (let i = 0; i < 5; i += 1) times.push((await timed(() => renderMyst(source))).time);
  highlighter.codeToTokensWithThemes = tokenize;
  console.log(`second render of ${count} code blocks: ${ms(median(times))} ms (5 renders), ${runs / 5} grammar runs each`);
  console.log(`  all samples: ${times.map(ms).join(" ")}`);
}

// Warm the engine and the grammar once, so that no first load is timed.
await renderMyst(documentOf(3));
for (const count of [200, 400]) await edit(count);
await codeBlocks(1600);
