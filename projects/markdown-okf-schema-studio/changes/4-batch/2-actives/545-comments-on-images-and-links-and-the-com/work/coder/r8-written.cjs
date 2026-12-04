// Round 8: which forms write something else, between two select2 result files. node r8-written.cjs <a.json> <b.json>
"use strict";
const path = require("node:path");
const [a, b] = process.argv.slice(2).map((f) => require(path.resolve(f)));
for (const row of b) {
  const old = a.find((r) => r.name === row.name);
  if (!old) console.log(row.name, "only in the second");
  else if (old.written !== row.written) console.log(row.name, "DIFF");
}
