// Prints a few of the entries a sweep left to inspect: node r5-odd.cjs <odd.json> [count]
"use strict";
const [file, count = "6"] = process.argv.slice(2);
const all = require(require("node:path").resolve(file));
const seen = new Set();
for (const d of all) {
  const key = JSON.stringify([d.problems, d.rendered]);
  if (seen.has(key)) continue;
  seen.add(key);
  console.log(`## ${d.from} ${JSON.stringify(d.source)} lines ${d.lines}\n  rendered ${JSON.stringify(d.rendered)}\n  problems ${JSON.stringify(d.problems)}\n  base ${JSON.stringify(d.base)}\n  e315 ${JSON.stringify(d.a)}\n  head ${JSON.stringify(d.b)}`);
  if (seen.size >= Number(count)) break;
}
console.log("entries", all.length);
