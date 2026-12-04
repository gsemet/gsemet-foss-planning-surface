// The head's placement tests with the round 8 rule disabled, in a copy of the compiled output.
// node norule.cjs <tree root>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");
const root = path.resolve(process.argv[2]);
const copy = path.join(root, "out", "verifier-norule");
fs.rmSync(copy, { recursive: true, force: true });
for (const part of ["src", "test"]) fs.cpSync(path.join(root, "out", part), path.join(copy, part), { recursive: true });
const file = path.join(copy, "src/core/comments/inFilePlacement.js");
const before = fs.readFileSync(file, "utf8");
const after = before.replace(/\(side === "end" && endsContainerImage\(source, scan, offset\)\)/, "false");
console.log("rule disabled in the copy:", before !== after);
fs.writeFileSync(file, after);
const run = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=spec",
  "out/verifier-norule/test/core/comments/inFilePlacement.test.js"], { cwd: root, encoding: "utf8" });
const lines = (run.stdout + run.stderr).split("\n");
console.log(lines.filter((l) => /^ℹ (tests|pass|fail|skipped)|^✖/u.test(l)).join("\n"));
fs.rmSync(copy, { recursive: true, force: true });
