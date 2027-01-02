// Runs the Chromium tests of CR-677 N times at head, from the worktree. Usage:
//   node runs.cjs <from> <to>          the two C5 tests alone, runs <from>..<to>
//   node runs.cjs files                ownScrollInChromium and readerScrollInChromium, once
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const run = (args, label) => {
  const started = Date.now();
  const result = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test", ...args],
    { cwd: process.cwd(), encoding: "utf8", env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" }, maxBuffer: 1e8 });
  fs.appendFileSync(path.join(__dirname, "runs.log"), `\n===== ${label} exit ${result.status}\n${result.stdout}${result.stderr}`);
  const count = (name) => (new RegExp(`^ℹ ${name} (\\d+)`, "mu").exec(result.stdout) || [])[1];
  const missed = (result.stdout.match(/missed the window/gu) || []).length;
  console.log(`${label}: exit ${result.status}, pass ${count("pass")}, fail ${count("fail")}, cancelled ${count("cancelled")}, missed windows ${missed}, ${
    Math.round((Date.now() - started) / 100) / 10} s`);
};

const file = "out/test/page/ownScrollInChromium.test.js";
if (process.argv[2] === "files") {
  run([file], "ownScrollInChromium, whole file");
  run(["out/test/page/readerScrollInChromium.test.js"], "readerScrollInChromium, whole file");
} else {
  for (let index = Number(process.argv[2]); index <= Number(process.argv[3]); index += 1) {
    run(["--test-name-pattern=an item added to a list field|an arrow key in a radio group taller", file], `C5 run ${index}`);
  }
}
