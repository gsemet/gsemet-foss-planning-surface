// Round 5: what is written for the heading word of the heading-in-item sources.
"use strict";
const lib = require("./r5-lib.cjs");

const cases = [
  ["top", "- ## Title\n  alpha bravo\n"],
  ["top-alone", "- ## Title\n"],
  ["fn", "x[^1]\n\nMiddle.\n\n[^1]: First.\n\n    - ## Title\n      alpha bravo\n      charlie delta\n"],
  ["fn-short", "x[^1]\n\n[^1]: First note.\n\n    - ## Title\n      alpha bravo\n"],
  ["note", ":::{note}\n- ## Title\n  alpha bravo\n:::\n"],
];

(async () => {
  for (const [name, source] of cases) {
    const page = await lib.T.head.frames.renderPage(source);
    const list = lib.words(page);
    const i = list.findIndex((item) => item.w === "Title");
    const edge = lib.edges(page, list, i, i);
    console.log(name, JSON.stringify(lib.posted(edge.start)), JSON.stringify(lib.posted(edge.end)));
    console.log("  ", JSON.stringify(await lib.comment("head", source, edge)));
  }
})().catch((error) => { console.error(error); process.exit(1); });
