// Prints the sanitized page of a case and the posted edges of a selection, on the worktree.
// node --import ./scripts/register-myst-patches.mjs <this> <cases.cjs> <name> [word]
"use strict";
const path = require("node:path");
const lib = require("./r5-lib.cjs");

(async () => {
  const cases = require(path.resolve(process.argv[2]));
  const [, source, pairs] = cases.find((c) => c[0] === process.argv[3]);
  console.log(await lib.T.head.frames.previewHtml(source));
  const page = await lib.T.head.frames.renderPage(source);
  const list = lib.words(page);
  for (const [from, to] of pairs) {
    if (process.argv[4] && from !== process.argv[4]) continue;
    const i = list.findIndex((x) => x.w === from);
    const j = list.findIndex((x, n) => n >= i && x.w === to);
    const edge = lib.edges(page, list, i, j);
    console.log(from, to, JSON.stringify({ start: edge.start, end: edge.end }));
  }
})().catch((error) => { console.error(error); process.exit(1); });
