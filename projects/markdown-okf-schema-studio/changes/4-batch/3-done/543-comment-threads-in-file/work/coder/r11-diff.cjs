// Groups the differences between two outputs of the page probe: written source, highlight, or only
// the exact flag. Usage: node r11-diff.cjs <before.txt> <after.txt> [show how many of each group]
"use strict";
const fs = require("node:fs");

function read(file) {
  const cases = new Map();
  let current;
  for (const line of fs.readFileSync(file, "utf8").split(/\r?\n/u)) {
    const head = /^=== (.*?)  source=/u.exec(line);
    if (head) {
      current = { written: "", result: "" };
      cases.set(head[1], current);
    } else if (current && line.startsWith("  \"")) current.written = line.trim();
    else if (current && line.startsWith("  ") && !line.startsWith("  selection=")) current.result = line.trim();
  }
  return cases;
}

const highlight = (result) => /highlight=(\[.*\])/u.exec(result)?.[1] ?? result;
const [first, second] = [read(process.argv[2]), read(process.argv[3])];
const show = Number(process.argv[4] ?? 0);
const groups = { "written and highlight": [], "written only": [], "highlight only": [], "flags only": [] };
for (const [name, before] of first) {
  const after = second.get(name);
  if (!after || (before.written === after.written && before.result === after.result)) continue;
  const written = before.written !== after.written;
  const marks = highlight(before.result) !== highlight(after.result);
  const group = written && marks ? "written and highlight" : written ? "written only" : marks ? "highlight only" : "flags only";
  groups[group].push({ name, before, after });
}
for (const [group, found] of Object.entries(groups)) {
  console.log(`## ${group}: ${found.length}`);
  for (const { name, before, after } of found.slice(0, show)) {
    console.log(`${name}\n  before ${before.written}\n         ${before.result}\n  after  ${after.written}\n         ${after.result}`);
  }
}
