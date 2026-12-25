// Usage: node listeners-run.mjs <empty folder>. Runs one test file with 1, 2 and 3 reporters.
import { spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";
const dir = process.argv[2];
fs.writeFileSync(path.join(dir, "a.test.mjs"), `import { test } from "node:test";\ntest("slow", () => new Promise((r) => setTimeout(r, 500)));\n`);
const probe = new URL("./listeners-probe.mjs", import.meta.url).href;
const reporters = [["spec", "stdout"], ["junit", "a.xml"], ["dot", "stderr"]];
for (let n = 1; n <= 3; n += 1) {
  const args = ["--import", probe, "--test"];
  for (const [r, d] of reporters.slice(0, n)) args.push(`--test-reporter=${r}`, `--test-reporter-destination=${d}`);
  const run = spawnSync(process.execPath, [...args, "a.test.mjs"], { cwd: dir, encoding: "utf8", env: { ...process.env, NODE_OPTIONS: "", NODE_NO_WARNINGS: "" } });
  const count = /end listeners on TestsStream: (\d+)/u.exec(run.stderr)?.[1];
  console.log(`node ${process.versions.node} reporters=${n} exit=${run.status} endListeners=${count} warning=${run.stderr.includes("MaxListenersExceededWarning")}`);
}
