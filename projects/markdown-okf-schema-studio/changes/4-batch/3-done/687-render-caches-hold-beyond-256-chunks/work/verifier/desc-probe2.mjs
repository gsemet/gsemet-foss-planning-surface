// CR-687 description pass. Run from the head's repository root:
//   node --import ./scripts/register-myst-patches.mjs <this file> <compiled src directory>
// More than 400 code blocks: does the first edit in another chunk highlight its blocks again?
import { createRequire } from "node:module";
import path from "node:path";

const src = path.resolve(process.argv[2]);
const require = createRequire(path.join(src, "x.js"));
const { renderMyst } = require(path.join(src, "core", "render", "mystRenderer.js"));
const highlight = require(path.join(src, "core", "render", "highlight.js"));

/** 300 sections of one chunk each, two code blocks in each. */
function documentOf(edited) {
  return Array.from({ length: 300 }, (_, i) => {
    const code = [0, 1].map((n) => `\`\`\`python\nvalue_${i}_${n} = ${i}\n\`\`\`\n`).join("\n");
    return `## Section ${i}\n\nThe ${edited.has(i) ? "word" : "thing"} here.\n\n${code}\n`;
  }).join("");
}

await renderMyst("```python\nwarm = 1\n```\n");
const highlighter = highlight.getHighlighter();
const tokenize = highlighter.codeToTokensWithThemes;
let runs = 0;
highlighter.codeToTokensWithThemes = (...args) => {
  runs += 1;
  return tokenize.apply(highlighter, args);
};

for (const second of [299, 1]) {
  highlight.clearHighlightCache();
  // A new word per case keeps the chunk cache of the earlier case out of the count.
  const source = (edited) => documentOf(edited).replaceAll("here.", `here ${second}.`);
  runs = 0;
  await renderMyst(source(new Set()));
  const cold = runs;
  runs = 0;
  await renderMyst(source(new Set([150])));
  const first = runs;
  runs = 0;
  await renderMyst(source(new Set([150, second])));
  console.log(`600 blocks: cold ${cold} runs; edit of chunk 150: ${first}; then first edit of chunk ${second}: ${runs}`);
}
