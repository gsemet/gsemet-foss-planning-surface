// Compares two outputs of r9-probe.cjs: lists the cases highlighted in the first and no longer, or
// written with inline markers in the first and with block markers in the second.
// Usage: node r11-compare-r9.cjs <before.txt> <after.txt>
"use strict";
const fs = require("node:fs");
const read = (file) => new Map(fs.readFileSync(file, "utf8").split(/^=== /mu).slice(1).map((block) => {
  const [head, written = "", ...rest] = block.split("\n");
  return [head, { written: written.trim(), result: rest.join("\n").trim() }];
}));
const marks = (c) => {
  const found = /highlight="([^\n]*)"/u.exec(c.result)?.[1] ?? "";
  return /^(?:\[?badge\]?|\[?orphan\]?)?$/u.test(found) ? "" : found;
};
// The written text is one JSON string: its line breaks are the two characters backslash and n.
const blockMarkers = (c) => (c.written.match(/(?:«S»\\n)|(?:\\n«E»)/gu) ?? []).length;
const [first, second] = [read(process.argv[2]), read(process.argv[3])];
let lost = 0;
for (const [name, before] of first) {
  const after = second.get(name);
  if (!after || (marks(before) && !marks(after)) || blockMarkers(after) > blockMarkers(before)) {
    lost += 1;
    console.log(`LOST? ${name}\n  before ${before.written}\n         ${before.result}\n  after  ${after?.written}\n         ${after?.result}`);
  }
}
console.log(`cases=${first.size} highlighted-before=${[...first.values()].filter(marks).length} highlighted-after=${[...second.values()].filter(marks).length} lost=${lost}`);
