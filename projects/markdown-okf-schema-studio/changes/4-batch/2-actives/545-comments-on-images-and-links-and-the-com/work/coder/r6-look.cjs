// Round 6: r6-look.cjs <differences.json> <kind regex> [count [skip]]: the shortest sources of a kind.
"use strict";
const fs = require("node:fs");
const lines = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const kinds = new RegExp(`^(?:${process.argv[3]})$`, "u");
const count = Number(process.argv[4] ?? 6);
const skip = Number(process.argv[5] ?? 0);
const kindOf = (l) => (l.kind && kinds.test(l.kind) ? l.kind : l.e315Lost && kinds.test("e315") ? "e315" : l.plain && kinds.test("plain") ? "plain" : undefined);
const found = lines.filter(kindOf).sort((a, b) => a.source.length - b.source.length);
const seen = new Set();
const unique = found.filter((l) => !seen.has(l.source) && seen.add(l.source));
console.log(found.length, "lines,", unique.length, "sources");
for (const l of unique.slice(skip, skip + count)) {
  console.log(`\n### [${l.set}] ${kindOf(l)} ${l.op} ${JSON.stringify(l.source)} ${JSON.stringify(l.words)} ${JSON.stringify(l.sel)} wanted ${JSON.stringify(l.wanted)}`);
  const cut = (s) => JSON.stringify(typeof s === "string" ? s.replace(/\n*\[T\]/u, "") : s);
  if (l.base !== undefined) console.log("base", cut(l.base), l.baseShows === undefined ? "" : `shows ${JSON.stringify(l.baseShows)}`);
  if (l.e315 !== undefined) console.log("e315", cut(l.e315));
  console.log("head", cut(l.head), l.shows === undefined ? "" : `shows ${JSON.stringify(l.shows)}`);
}
