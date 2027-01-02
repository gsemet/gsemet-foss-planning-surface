// CR-687 description pass. Run from a repository root:
//   node --import ./scripts/register-myst-patches.mjs <this file> <compiled src directory>
// Counts grammar runs at a one-word edit, and says whether inline code alone loads the highlighter.
import { createRequire } from "node:module";
import path from "node:path";

const src = path.resolve(process.argv[2]);
const require = createRequire(path.join(src, "x.js"));
const { renderMyst } = require(path.join(src, "core", "render", "mystRenderer.js"));
const highlightFile = require.resolve(path.join(src, "core", "render", "highlight.js"));
const loaded = () => require.cache[highlightFile] !== undefined;

await renderMyst("# Title\n\nText.\n");
console.log(`no code at all: highlighter loaded ${loaded()}`);
await renderMyst("# Title\n\nText with `inline` code.\n");
console.log(`inline code, no code block: highlighter loaded ${loaded()}`);

const highlight = require(highlightFile);
await renderMyst("```python\nwarm = 1\n```\n");
const highlighter = highlight.getHighlighter();
const tokenize = highlighter.codeToTokensWithThemes;
let runs = 0;
highlighter.codeToTokensWithThemes = (...args) => {
  runs += 1;
  return tokenize.apply(highlighter, args);
};

/** 400 sections of one chunk each; the first `blocks` of them hold one code block. */
function documentOf(blocks, edited) {
  return Array.from({ length: 400 }, (_, i) => {
    const code = i < blocks ? `\n\`\`\`python\nvalue_${blocks}_${i} = ${i}\n\`\`\`\n` : "";
    return `## Section ${i}\n\nThe ${i === 200 ? edited : "thing"} here.\n${code}\n`;
  }).join("");
}

for (const blocks of [100, 400]) {
  highlight.clearHighlightCache();
  runs = 0;
  await renderMyst(documentOf(blocks, "thing"));
  const cold = runs;
  runs = 0;
  await renderMyst(documentOf(blocks, "word"));
  console.log(`400 chunks, ${blocks} code blocks: cold ${cold} grammar runs, one-word edit ${runs}`);
}
