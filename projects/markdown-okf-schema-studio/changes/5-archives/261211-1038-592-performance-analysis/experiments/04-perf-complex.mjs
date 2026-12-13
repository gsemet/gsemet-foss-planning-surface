/**
 * Repository path: scripts/perf-complex.mjs
 *
 * Replays the complex-document performance campaign (CR 592) on this checkout, on Windows with an
 * unlocked, unused screen:
 *
 *   node scripts/perf-complex.mjs                 the whole campaign
 *   node scripts/perf-complex.mjs journeys 500k   the three launches of one size
 *   node scripts/perf-complex.mjs one <name> '<json run>'   one launch, e.g. a variant or a profile
 *
 * Reports are written to out/reports/perf-complex/<name>.json, logs next to them. `npm run compile`
 * and `npm run bundle` must have run (the whole campaign runs them itself).
 */
import { spawnSync, execSync } from "node:child_process";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

const root = path.resolve(import.meta.dirname, "..");
const out = path.join(root, "out", "reports", "perf-complex");
const ALL = ["open", "scroll", "select", "comment", "type", "live"];

/** The processor load (percent) and free memory just before a launch. */
function load() {
  const percent = execSync(
    'powershell.exe -NoProfile -Command "(Get-CimInstance Win32_Processor).LoadPercentage"', { encoding: "utf8" }).trim();
  return { cpuPercent: Number(percent), freeMemoryGB: Math.round((os.freemem() / 2 ** 30) * 10) / 10 };
}

/** Waits for three samples in a row, 10 s apart, under 20 % of load (at most 30 minutes). */
function waitQuiet() {
  const started = Date.now();
  for (let calm = 0; calm < 3 && Date.now() - started < 30 * 60_000;) {
    calm = load().cpuPercent < 20 ? calm + 1 : 0;
    if (calm < 3) Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 10_000);
  }
  return Math.round((Date.now() - started) / 1000);
}

function launch(name, run) {
  fs.mkdirSync(out, { recursive: true });
  const output = path.join(out, `${name}.json`);
  fs.rmSync(output, { force: true });
  const waitedSeconds = waitQuiet();
  const before = load();
  const started = Date.now();
  console.log(`perf-complex: ${name}, load before ${JSON.stringify(before)}`);
  const result = spawnSync(process.execPath, ["out/test/integration/run-tests.js", "--trusted-only"], {
    cwd: root,
    encoding: "utf8",
    maxBuffer: 256 * 1024 * 1024,
    env: {
      ...process.env,
      STUDIO_REAL_INPUT_SCENARIO: "perf-complex",
      STUDIO_PERF_COMPLEX: JSON.stringify({ ...run, output }),
      STUDIO_LAUNCH_TIMEOUT_MS: String(45 * 60_000),
    },
  });
  fs.writeFileSync(path.join(out, `${name}.log`), `${result.stdout}\n${result.stderr}`);
  const seconds = Math.round((Date.now() - started) / 1000);
  const entry = { name, exit: result.status, seconds, waitedSeconds, loadBefore: before, loadAfter: load(), startedAt: new Date(started).toISOString() };
  fs.appendFileSync(path.join(out, "launches.jsonl"), `${JSON.stringify(entry)}\n`);
  console.log(`perf-complex: ${name} exit ${result.status} in ${seconds} s`);
}

function journeys(size) {
  for (const k of [1, 2, 3]) launch(`${size}-mix-${k}`, { size, variant: "mix", journeys: ALL });
}

const [mode, first, second] = process.argv.slice(2);
if (mode === "journeys") {
  journeys(first);
} else if (mode === "one") {
  launch(first, JSON.parse(second));
} else {
  execSync("npm run compile", { cwd: root, stdio: "inherit" });
  execSync("npm run bundle", { cwd: root, stdio: "inherit" });
  journeys("500k");
  journeys("2m");
  launch("session", { size: "500k", variant: "mix", journeys: [], session: true, sessionMinutes: 10, restSeconds: 120 });
}
