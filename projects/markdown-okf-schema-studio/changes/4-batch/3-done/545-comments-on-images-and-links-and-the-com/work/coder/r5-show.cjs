// Prints, for each selection of a cases file, the comment and Copy as Markdown of the three trees.
// node --import ./scripts/register-myst-patches.mjs <this> <cases.cjs> [name filter]
"use strict";
const path = require("node:path");
const lib = require("./r5-lib.cjs");

(async () => {
  const cases = require(path.resolve(process.argv[2]));
  const filter = process.argv[3] && new RegExp(process.argv[3]);
  for (const [name, source, pairs] of cases) {
    if (filter && !filter.test(name)) continue;
    console.log(`## ${name} ${JSON.stringify(source)}`);
    for (const [from, to] of pairs) {
      const out = {};
      for (const k of ["base", "e315", "head"]) {
        const page = await lib.T[k].frames.renderPage(source);
        const list = lib.words(page);
        const i = list.findIndex((x) => x.w === from);
        const j = list.findIndex((x, n) => n >= i && x.w === to);
        if (i < 0 || j < 0) { out[k] = { comment: "NOT ON PAGE", copy: [] }; continue; }
        const edge = lib.edges(page, list, i, j);
        out[k] = { comment: await lib.comment(k, source, edge), copy: lib.copy(k, source, edge) };
      }
      console.log(`  ${from}..${to}`);
      let last;
      for (const k of ["base", "e315", "head"]) {
        const text = `comment ${JSON.stringify(out[k].comment)}\n           copy ${JSON.stringify(out[k].copy)}`;
        console.log(`    ${k}: ${text === last ? "(same as above)" : text}`);
        last = text;
      }
    }
  }
})().catch((error) => { console.error(error); process.exit(1); });
