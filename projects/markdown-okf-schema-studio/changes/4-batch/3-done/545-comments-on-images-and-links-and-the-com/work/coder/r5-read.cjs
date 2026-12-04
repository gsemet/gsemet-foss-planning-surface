// Prints a few differences of one kind: node r5-read.cjs <file> <op regex> <kind> [count]
"use strict";
const [file, op, kind, count = "6"] = process.argv.slice(2);
const all = require(require("node:path").resolve(file)).filter((d) => new RegExp(op, "u").test(d.op) && d.kind === kind);
console.log(all.length);
const seen = new Set();
let shown = 0;
for (const d of all) {
  if (seen.has(d.source)) continue;
  seen.add(d.source);
  console.log(`## ${d.set} ${d.op} ${JSON.stringify(d.source.slice(0, 300))}\n  words ${JSON.stringify(d.words)} wanted ${d.wanted}${d.old === undefined ? "" : `\n  old ${d.old}\n  now ${d.now}`}\n  e315 ${JSON.stringify(String(d.before).slice(0, 400))}\n  head ${JSON.stringify(String(d.after).slice(0, 400))}`);
  if (++shown >= Number(count)) break;
}
console.log("distinct sources", new Set(all.map((d) => d.source)).size);
