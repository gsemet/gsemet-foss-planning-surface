// Verifier probe, run from the CR worktree after probe_setup.mjs: the one case of
// test/build/visualScope.test.ts that keeps the equality list equal to the corpus, on the head's
// list and on three broken copies of it (in the mutant tree).
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const run = (tree) => {
  const result = spawnSync(process.execPath, ["--test", "--test-reporter=spec", "--test-name-pattern=list of the equality tests", "out/test/build/visualScope.test.js"],
    { cwd: path.join(process.cwd(), "out/verifier", tree), encoding: "utf8" });
  const lines = (result.stdout + result.stderr).split(/\r?\n/u);
  return `exit ${result.status}; ${lines.filter((line) => /^ℹ (tests|pass|fail) |AssertionError|^\s+[+-] /u.test(line)).map((line) => line.trim()).join(" | ")}`;
};

console.log(`head list: ${run("head")}`);
const list = path.join(process.cwd(), "out/verifier/mutant/scripts/equality-scope-paths.txt");
const original = fs.readFileSync(list, "utf8");
for (const [label, content] of [
  ["a shipped document missing", original.replace("docs/user/review-comments.md\n", "")],
  ["the list itself missing", original.replace("\nscripts/equality-scope-paths.txt", "\n")],
  ["another path added", `${original}docs/index.md\n`],
]) {
  fs.writeFileSync(list, content);
  console.log(`${label}: ${run("mutant")}`);
}
fs.writeFileSync(list, original);
