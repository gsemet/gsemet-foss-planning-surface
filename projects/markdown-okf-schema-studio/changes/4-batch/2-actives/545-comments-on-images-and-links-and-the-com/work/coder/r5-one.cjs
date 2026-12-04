// Round 5: one source and word pair from the differences file, with what each tree writes.
// node --import ./scripts/register-myst-patches.mjs <this> <differences.json> <kind> <n>
"use strict";
const fs = require("node:fs");
const lib = require("./r5-lib.cjs");

(async () => {
  const rows = JSON.parse(fs.readFileSync(process.argv[2], "utf8")).filter((r) => r.op === "comment" && r.kind === process.argv[3]);
  for (const n of process.argv.slice(4).map(Number)) {
    const { source, i, j } = rows[n];
    const page = await lib.T.head.frames.renderPage(source);
    const edge = lib.edges(page, lib.words(page), i, j);
    console.log(n, JSON.stringify(source));
    console.log("  posted", JSON.stringify(lib.posted(edge.start)), JSON.stringify(lib.posted(edge.end)));
    for (const k of ["head", "e315"]) console.log(" ", k, JSON.stringify(await lib.comment(k, source, edge)));
  }
})().catch((error) => { console.error(error); process.exit(1); });
