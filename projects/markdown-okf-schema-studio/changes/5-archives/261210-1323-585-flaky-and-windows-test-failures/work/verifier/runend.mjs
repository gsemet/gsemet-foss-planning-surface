// Verifier for CR-585: the integration run end test with a process list that answers after 25 s,
// forced in compiled out/ only. Run from the worktree root after `npm run compile`.
import { execFileSync, spawnSync } from "node:child_process";
import * as fs from "node:fs";

const file = "out/test/build/integrationRunEnd.test.js";
const run = (label) => {
  const result = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=spec", file],
    { encoding: "utf8", timeout: 300_000, maxBuffer: 1 << 26 });
  const keep = `${result.stdout}${result.stderr}`.split(/\r?\n/u).filter((line) => /^ *(✔|✖|ℹ (tests|pass|fail|skipped))/u.test(line));
  console.log(`== ${label}: exit ${result.status}\n${keep.slice(0, 14).join("\n")}`);
};

const text = fs.readFileSync(file, "utf8");
const search = "listProcesses: async () => [],";
if (text.split(search).length !== 2) throw new Error("expected one match");
fs.writeFileSync(file, text.replace(search, "listProcesses: () => new Promise((r) => setTimeout(() => r([]), 25_000)),"));
run("forced 25 s process list");
execFileSync(process.execPath, ["node_modules/typescript/bin/tsc", "-p", "."], { stdio: "inherit" });
for (let i = 1; i <= 3; i += 1) run(`as committed, run ${i}`);
