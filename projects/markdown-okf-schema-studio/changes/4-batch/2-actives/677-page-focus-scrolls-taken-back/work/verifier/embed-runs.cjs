// Runs the canvas test that failed in the embed job of CI, N times, from the current directory.
// Usage: node embed-runs.cjs <runs> <label>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");

const [runs, label] = process.argv.slice(2);
for (let index = 1; index <= Number(runs); index += 1) {
  const started = Date.now();
  const result = spawnSync(process.execPath,
    ["--test", "--test-name-pattern=same-thread Copilot reply", "out/test/embed/copilotCanvas.test.js"],
    { cwd: process.cwd(), encoding: "utf8", env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" }, maxBuffer: 1e8 });
  fs.appendFileSync(path.join(__dirname, "embed-runs.log"), `\n===== ${label} run ${index} exit ${result.status}\n${result.stdout}${result.stderr}`);
  const count = (name) => (new RegExp(`^ℹ ${name} (\\d+)`, "mu").exec(result.stdout) || [])[1];
  console.log(`${label} run ${index}: exit ${result.status}, pass ${count("pass")}, fail ${count("fail")}, ${
    Math.round((Date.now() - started) / 100) / 10} s`);
}
