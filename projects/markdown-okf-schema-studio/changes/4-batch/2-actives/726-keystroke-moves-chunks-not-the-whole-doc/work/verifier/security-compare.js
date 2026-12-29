// Compares two outputs of security-probe.js. Usage: node security-compare.js <previous.json> <head.json>
"use strict";
const fs = require("node:fs");
const read = (file) => JSON.parse(fs.readFileSync(file, "utf8"));
const [before, after] = process.argv.slice(2).map(read);
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const unique = (list) => [...new Set(list)];
before.forEach((old, i) => {
  const now = after[i];
  console.log([
    `${now.variant} / ${now.label} (from chunks ${now.fromChunks})`,
    `content, loads, active as before: ${["content", "loads", "active"].every((k) => same(old.chunked[k], now.chunked[k]))}`,
    `head chunked = head whole page: content ${now.chunked.content === now.whole.content}, diagnostics ${same(now.chunked.diagnostics, now.whole.diagnostics)}`,
    `distinct diagnostics as before: ${same(unique(old.chunked.diagnostics), unique(now.chunked.diagnostics))}`,
    `diagnostics ${old.chunked.diagnostics.length} -> ${now.chunked.diagnostics.length} (whole ${now.whole.diagnostics.length})`,
    `active left ${JSON.stringify(now.chunked.active)}`,
  ].join(" | "));
});
console.log("loads at head, first step:", JSON.stringify(after[0].chunked.loads));
console.log("codes at head:", JSON.stringify(unique(after.flatMap((s) => s.chunked.diagnostics.map((d) => d.split(" ")[0]))).sort()));
