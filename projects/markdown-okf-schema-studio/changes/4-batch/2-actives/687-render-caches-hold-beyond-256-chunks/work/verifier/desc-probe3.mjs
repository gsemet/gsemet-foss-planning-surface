// CR-687 second description pass. Run from the head's repository root:
//   node --import ./scripts/register-myst-patches.mjs <this file> <compiled src directory>
// Past 400 code blocks: does a one-word edit highlight every block again?
import { createRequire } from "node:module";
import path from "node:path";

const src = path.resolve(process.argv[2]);
const require = createRequire(path.join(src, "x.js"));
const { renderMyst } = require(path.join(src, "core", "render", "mystRenderer.js"));
const highlight = require(path.join(src, "core", "render", "highlight.js"));
const { splitIntoRenderChunks } = require(path.join(src, "core", "render", "incrementalRender.js"));

/** 400 sections of one chunk each (60 lines or more); `blocks` code blocks, spread from the first section on. */
function documentOf(blocks, edited) {
  return Array.from({ length: 400 }, (_, i) => {
    const count = Math.floor(blocks / 400) + (i < blocks % 400 ? 1 : 0);
    const code = Array.from({ length: count }, (_, n) => `\n\`\`\`python\nvalue_${blocks}_${i}_${n} = ${i}\n\`\`\`\n`).join("");
    return `## Section ${i}\n\nThe ${i === 200 ? edited : "thing"} here ${blocks}.\n${code}\n${"Filler line.\n".repeat(60)}\n`;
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

for (const blocks of [400, 401, 600]) {
  highlight.clearHighlightCache();
  runs = 0;
  await renderMyst(documentOf(blocks, "thing"));
  const cold = runs;
  runs = 0;
  await renderMyst(documentOf(blocks, "word"));
  console.log(`${splitIntoRenderChunks(documentOf(blocks, "word"), 1).length} chunks, ${blocks} code blocks: cold ${cold} grammar runs, one-word edit ${runs}`);
}
