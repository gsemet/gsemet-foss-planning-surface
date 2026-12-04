// Round 4: compare the verifier's probe results on the committed head with the same probes on the worktree.
// node <this> <results folder of the verifier> <folder of my outputs> <name>...
"use strict";
const path = require("node:path");

const [head, mine, ...names] = process.argv.slice(2);
const view = (r) => ({
  posted: r.posted, error: r.error, refused: r.refused, written: r.written,
  domSame: r.domSame, plainSame: r.plainSame, marks: JSON.stringify(r.marks),
});
for (const name of names) {
  const before = new Map(require(path.resolve(head, `${name}-head.json`)).map((r) => [r.name, r]));
  const after = require(path.resolve(mine, `${name}.json`));
  let same = 0;
  for (const r of after) {
    const old = before.get(r.name);
    if (!old) { console.log(`${name} ${r.name}: not in the head results`); continue; }
    const a = view(old);
    const b = view(r);
    const keys = Object.keys(b).filter((k) => a[k] !== b[k]);
    if (keys.length === 0) { same++; continue; }
    console.log(`## ${name} ${r.name}`);
    for (const k of keys) console.log(`   ${k}: head ${JSON.stringify(a[k])}\n   ${k}: here ${JSON.stringify(b[k])}`);
  }
  console.log(`${name}: ${same} of ${after.length} the same, head results ${before.size}`);
}
