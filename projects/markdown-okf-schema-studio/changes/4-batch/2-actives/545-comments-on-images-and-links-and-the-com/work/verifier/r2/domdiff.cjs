// The differing part of a case's page, source against written: node domdiff.cjs <results.json> <name filter>
"use strict";
const [file, filter] = process.argv.slice(2);
for (const r of require(require("node:path").resolve(file))) {
  if (!new RegExp(filter).test(r.name) || !r.domDiff) continue;
  const { before: a, after: b } = r.domDiff;
  let s = 0;
  while (s < a.length && a[s] === b[s]) s++;
  let e = 0;
  while (e < a.length - s && e < b.length - s && a[a.length - 1 - e] === b[b.length - 1 - e]) e++;
  console.log(`## ${r.name} written=${JSON.stringify(r.written)}`);
  console.log(`   source page  ...${JSON.stringify(a.slice(Math.max(0, s - 60), a.length - e + 60))}`);
  console.log(`   written page ...${JSON.stringify(b.slice(Math.max(0, s - 60), b.length - e + 60))}`);
}
