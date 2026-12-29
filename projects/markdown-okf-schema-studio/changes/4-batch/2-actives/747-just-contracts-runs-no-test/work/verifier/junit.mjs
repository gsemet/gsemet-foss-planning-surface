// Verifier: counts the test cases of CI's JUnit reports, base against head. Argument: the artifacts
// folder, holding base/<artifact>/... and head/<artifact>/...
import * as fs from "node:fs";
import * as path from "node:path";

const root = path.resolve(process.argv[2]);
const files = [
  "reports-static-unit-attempt-1/unit/tests-unit.xml",
  "reports-static-windows-unit-attempt-1/unit/tests-unit.xml",
  "reports-static-attempt-1/security/tests-security.xml",
  "reports-static-attempt-1/clip-kit/tests-clip-kit.xml",
  "reports-static-attempt-1/contract/tests-sphinx.xml",
];
const read = (side, file) => {
  const xml = fs.readFileSync(path.join(root, side, file), "utf8");
  const cases = [...xml.matchAll(/<testcase((?:\s+[\w:-]+="[^"]*")*)\s*(\/>|>([\s\S]*?)<\/testcase>)/g)].map((m) => ({
    name: /\bname="([^"]*)"/.exec(m[1])?.[1],
    skipped: /<skipped\b/.test(m[3] ?? ""),
    failed: /<failure\b|<error\b/.test(m[3] ?? ""),
  }));
  return cases;
};
const tally = (cases) => `total=${cases.length} skipped=${cases.filter((c) => c.skipped).length} failed=${cases.filter((c) => c.failed).length}`;
const difference = (a, b) => {
  const left = new Map();
  for (const c of b) left.set(c.name, (left.get(c.name) ?? 0) + 1);
  return a.filter((c) => {
    const n = left.get(c.name) ?? 0;
    if (n > 0) left.set(c.name, n - 1);
    return n === 0;
  }).map((c) => c.name);
};
for (const file of files) {
  const before = read("base", file);
  const after = read("head", file);
  console.log(`## ${file}\n  base ${tally(before)}\n  head ${tally(after)}`);
  for (const name of difference(after, before)) console.log(`  + ${name}`);
  for (const name of difference(before, after)) console.log(`  - ${name}`);
  if (file.includes("unit/")) {
    for (const c of after.filter((c) => /pattern (that )?match|patterns that match|an empty pattern/.test(c.name)))
      console.log(`  head case: ${c.skipped ? "SKIPPED" : c.failed ? "FAILED" : "passed"} ${c.name}`);
  }
}
const oldContract = fs.readFileSync(path.join(root, "base", "reports-static-attempt-1/contract/tests-contract.xml"), "utf8");
console.log(`## base tests-contract.xml: testcases=${(oldContract.match(/<testcase\b/g) ?? []).length} ${/<!-- tests \d+ -->/.exec(oldContract)?.[0]}`);
console.log(`## head tests-contract.xml present: ${fs.existsSync(path.join(root, "head", "reports-static-attempt-1/contract/tests-contract.xml"))}`);
