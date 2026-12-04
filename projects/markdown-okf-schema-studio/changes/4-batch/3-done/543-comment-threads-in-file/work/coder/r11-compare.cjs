// Compares two outputs of r11-page-probe.cjs (or r10's). Lists the cases that were inline or
// highlighted in the first and are no longer, and with --all every case that differs.
// Usage: node r11-compare.cjs <before.txt> <after.txt> [--all]
"use strict";
const fs = require("node:fs");

function read(file) {
  const cases = new Map();
  let current;
  for (const line of fs.readFileSync(file, "utf8").split(/\r?\n/u)) {
    const head = /^=== (.*?)  source=/u.exec(line);
    if (head) {
      current = { name: head[1], written: "", result: "" };
      cases.set(head[1], current);
    } else if (current && line.startsWith("  \"")) current.written = line.trim();
    else if (current && line.startsWith("  ") && !line.startsWith("  selection=")) current.result = line.trim();
  }
  return cases;
}

const marks = (result) => {
  const found = /highlight=(\[.*\])/u.exec(result);
  return found ? JSON.parse(found[1]).filter((mark) => mark !== "[badge]" && mark !== "[orphan]") : [];
};
const inline = (c) => c.written !== "" && !c.result.includes("BLOCK-MARKER");

const [first, second] = [read(process.argv[2]), read(process.argv[3])];
const all = process.argv.includes("--all");
let lost = 0;
let differ = 0;
let bad = 0;
for (const [name, before] of first) {
  const after = second.get(name);
  if (!after) {
    console.log(`MISSING ${name}`);
    continue;
  }
  if (/studio=CHANGED|plain=CHANGED|ERROR/u.test(after.result)) {
    bad += 1;
    console.log(`BAD ${name}: ${after.result}`);
  }
  const reasons = [];
  if (inline(before) && !inline(after)) reasons.push("no longer inline");
  if (marks(before.result).length > 0 && marks(after.result).length === 0) reasons.push("no longer highlighted");
  if (before.written !== after.written || before.result !== after.result) differ += 1;
  if (reasons.length > 0) lost += 1;
  if (reasons.length > 0 || (all && (before.written !== after.written || before.result !== after.result))) {
    console.log(`${reasons.length ? `LOST (${reasons.join(", ")})` : "DIFF"} ${name}`);
    console.log(`  before ${before.written}\n         ${before.result}`);
    console.log(`  after  ${after.written}\n         ${after.result}`);
  }
}
console.log(`cases=${first.size} differ=${differ} lost=${lost} bad=${bad}`);
