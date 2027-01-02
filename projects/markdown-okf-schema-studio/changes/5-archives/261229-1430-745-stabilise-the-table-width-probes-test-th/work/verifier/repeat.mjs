// Runs the width verdicts test file N times in a row from the worktree (cwd), STUDIO_REQUIRE_CHROMIUM=1.
// Usage: node repeat.mjs <label> <count> <raw log>. One line per run on stdout; full output in the raw log.
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";

const [label, count, raw] = process.argv.slice(2);
const args = ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=spec",
  "out/test/page/widthVerdictsInChromium.test.js"];
const busy = () => os.cpus().reduce((sum, c) => {
  const total = Object.values(c.times).reduce((a, b) => a + b, 0);
  return [sum[0] + total - c.times.idle, sum[1] + total];
}, [0, 0]);
fs.writeFileSync(raw, "");
let passed = 0;
for (let run = 1; run <= Number(count); run += 1) {
  const started = Date.now();
  const before = busy();
  const done = spawnSync(process.execPath, args, {
    env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" }, encoding: "utf8", maxBuffer: 64 * 1024 * 1024,
  });
  const after = busy();
  const out = `${done.stdout ?? ""}${done.stderr ?? ""}`;
  fs.appendFileSync(raw, `===== ${label} run ${run} exit ${done.status}\n${out}\n`);
  const figure = (name) => new RegExp(`\\b${name} (\\d+)`).exec(out)?.[1] ?? "?";
  const ok = done.status === 0 && figure("fail") === "0" && figure("skipped") === "0";
  if (ok) passed += 1;
  console.log(`${label} run ${run}/${count}: exit ${done.status} tests ${figure("tests")} pass ${figure("pass")} fail ${figure("fail")} skipped ${figure("skipped")} ${Math.round((Date.now() - started) / 1000)}s cpu ${Math.round(100 * (after[0] - before[0]) / (after[1] - before[1]))}%`);
}
console.log(`${label}: ${passed}/${count} runs passed`);
process.exit(passed === Number(count) ? 0 : 1);
