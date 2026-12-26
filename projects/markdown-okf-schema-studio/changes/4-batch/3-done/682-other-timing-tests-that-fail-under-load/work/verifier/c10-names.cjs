// C10: compares the test names and states of the CI JUnit reports of the base and of the head.
// Usage: node c10-names.cjs <ci-base dir> <ci-head dir>
const fs = require("node:fs");
const path = require("node:path");

const [baseDir, headDir] = process.argv.slice(2);

function xmls(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    return entry.isDirectory() ? xmls(full) : entry.name.endsWith(".xml") ? [full] : [];
  });
}

function cases(file) {
  const found = [];
  const stack = [];
  const text = fs.readFileSync(file, "utf8");
  const token = /<testsuite name="([^"]*)"[^>]*?(\/?)>|<\/testsuite>|<testcase name="([^"]*)"[^>]*?(\/>|>[\s\S]*?<\/testcase>)/gu;
  for (const match of text.matchAll(token)) {
    if (match[0] === "</testsuite>") stack.pop();
    else if (match[1] !== undefined) {
      if (match[2] !== "/") stack.push(match[1]);
    } else {
      const body = match[4];
      const state = body.includes("type=\"todo\"") ? "todo" : body.includes("<skipped") ? "skip" : body.includes("<failure") ? "fail" : "pass";
      found.push([[...stack, match[3]].join(" > "), state]);
    }
  }
  return found;
}

const groups = new Map();
for (const [side, dir] of [["base", baseDir], ["head", headDir]]) {
  for (const file of xmls(dir)) {
    const report = path.relative(dir, file).split(path.sep)[0].replace(/-attempt-\d+$/u, "");
    if (!groups.has(report)) groups.set(report, { base: [], head: [] });
    groups.get(report)[side].push(...cases(file));
  }
}
const count = (list) => list.reduce((map, [name, state]) => {
  const key = `${name}\u0000${state}`;
  return map.set(key, (map.get(key) ?? 0) + 1);
}, new Map());
for (const [report, { base, head }] of [...groups].sort()) {
  const left = count(base);
  const right = count(head);
  const gone = [...left].filter(([key, n]) => (right.get(key) ?? 0) < n).map(([key]) => key.split("\u0000"));
  const added = [...right].filter(([key, n]) => (left.get(key) ?? 0) < n).map(([key]) => key.split("\u0000"));
  const tally = (list) => ["pass", "fail", "skip", "todo"].map((state) => `${state} ${list.filter((entry) => entry[1] === state).length}`).join(", ");
  console.log(`${report}: base ${base.length} (${tally(base)}); head ${head.length} (${tally(head)}); only in base ${gone.length}; only in head ${added.length}`);
  for (const [name, state] of gone.slice(0, 15)) console.log(`  - [${state}] ${name}`);
  for (const [name, state] of added.slice(0, 15)) console.log(`  + [${state}] ${name}`);
}
