// Prints the posted edges of each selection of the cases files, and what the worktree writes.
// node --import ./scripts/register-myst-patches.mjs <this> <cases.cjs...>
"use strict";
const path = require("node:path");
const lib = require("./r5-lib.cjs");

(async () => {
  for (const file of process.argv.slice(2)) {
    for (const [name, source, pairs] of require(path.resolve(file))) {
      const page = await lib.T.head.frames.renderPage(source);
      const list = lib.words(page);
      console.log(`## ${name} ${JSON.stringify(source)}`);
      for (const [from, to] of pairs) {
        const i = list.findIndex((x) => x.w === from);
        const j = list.findIndex((x, n) => n >= i && x.w === to);
        const edge = lib.edges(page, list, i, j);
        const one = (e) => (e.frames.length ? lib.posted(e) : "NOFRAME");
        console.log(`  ${from}..${to} start ${JSON.stringify(one(edge.start))} end ${JSON.stringify(one(edge.end))}`);
        console.log(`    ${JSON.stringify(await lib.comment("head", source, edge))}`);
      }
    }
  }
})().catch((error) => { console.error(error); process.exit(1); });
