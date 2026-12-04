// compact view of one or two result files: node show.cjs <head.json> [base.json] [name filter]
"use strict";
const [h, b, f] = process.argv.slice(2);
const head = require(h);
const base = b && b !== "-" ? new Map(require(b).map((x) => [x.name, x])) : new Map();
const line = (x) => x.error || x.refused ? `ERROR ${x.error || x.refused}`
  : `${JSON.stringify(x.written)}\n        dom=${x.domSame} px=${x.pixelsSame} plain=${x.plainSame} marks=${JSON.stringify(x.marks)}`;
for (const x of head) {
  if (f && !new RegExp(f).test(x.name)) continue;
  console.log(`## ${x.name}  src=${JSON.stringify(x.source)}\n   sel=${JSON.stringify(x.selected && x.selected.text)} img=${x.selected && x.selected.images}`);
  console.log(`   head: ${line(x)}`);
  const o = base.get(x.name);
  if (o) console.log(`   base: ${line(o)}`);
}
