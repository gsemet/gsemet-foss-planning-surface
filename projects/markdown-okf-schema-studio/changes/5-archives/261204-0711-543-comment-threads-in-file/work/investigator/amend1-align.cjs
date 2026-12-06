// Does today's selection mapping (alignRendered, as edgeOffset of inFilePlacement.ts calls it)
// find a selection edge inside a table, a list-table or an admonition? Reads only.
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const { alignRendered, buildLineTable, renderedCharacters } = require(path.join(WT, "out/src/core/mapping/rawCopyAlignment.js"));
const cases = [
  ["pipe table, frame = table lines 3-6", "Intro.\n\n| Step | Time |\n| --- | --- |\n| Backend | 120 ms |\n| Frontend | 80 ms |\n", 3, 6, "Step\nTime\nBackend\n120 ms\nFrontend\n80 ms", "120"],
  ["bare pipe table", "Intro.\n\nStep | Time\n--- | ---\nBackend | 120 ms\n", 3, 5, "Step Time Backend 120 ms", "120"],
  ["list-table (figure is atomic: page sends empty text) with cell text anyway", "Intro.\n\n:::{list-table}\n* - Step\n  - Time\n:::\n", 3, 6, "Step Time", "Time"],
  ["colon note, frame = paragraph line 4", "Intro.\n\n:::{note}\nFirst line of note.\n:::\n", 4, 4, "First line of note.", "line"],
];
for (const [name, source, line, endLine, text, word] of cases) {
  const spans = alignRendered(source, buildLineTable(source), line, endLine, renderedCharacters(text));
  const at = renderedCharacters(text.slice(0, text.indexOf(word))).length;
  const offset = spans?.[at]?.start;
  console.log(`${name}: ${spans ? `start of "${word}" at source offset ${offset} -> ${JSON.stringify(source.slice(offset, offset + word.length))}` : "undefined (no alignment)"}`);
}
