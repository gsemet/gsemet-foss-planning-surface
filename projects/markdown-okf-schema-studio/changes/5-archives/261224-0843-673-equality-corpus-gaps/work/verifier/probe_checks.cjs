// Verifier probe, run from the CR worktree: runs the `run` script of the job `checks`, read from
// .github/workflows/ci.yml at the head, on every result of the six jobs of the visual and equality
// stages (4^6) under each pair of verdicts, and on other jobs and missing verdicts.
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");
const yaml = require(path.join(process.cwd(), "node_modules/yaml"));

const job = yaml.parse(fs.readFileSync(".github/workflows/ci.yml", "utf8")).jobs.checks;
const script = job.steps.find((step) => step.run).run;
const scoped = ["visual", "visual-2", "visual-3", "visual-4", "equality", "report"];
const results = ["success", "failure", "cancelled", "skipped"];
const env = (values) => ({
  RESULTS: job.needs.map((need) => values[need] ?? "success").join(" "),
  VISUAL_RESULTS: scoped.map((need) => values[need] ?? "success").join(" "),
});

const rows = [];
const add = (label, values, visual, equality) => rows.push({ label, ...env(values), visual, equality });
for (const [visual, equality] of [["false", "false"], ["false", "true"], ["true", "true"]]) {
  for (let n = 0; n < results.length ** scoped.length; n++) {
    let rest = n;
    const values = {};
    for (const name of scoped) { values[name] = results[rest % 4]; rest = Math.floor(rest / 4); }
    add("six", values, visual, equality);
  }
}
const six = Object.fromEntries(scoped.map((name) => [name, "skipped"]));
const five = { ...six, equality: "success" };
for (const other of job.needs.filter((need) => !scoped.includes(need))) {
  for (const result of ["skipped", "failure", "cancelled"]) {
    add(`${other} ${result}, six skipped`, { ...six, [other]: result }, "false", "false");
    add(`${other} ${result}, five skipped`, { ...five, [other]: result }, "false", "true");
  }
}
for (const [visual, equality] of [["", ""], ["", "false"], ["", "true"], ["false", ""], ["true", ""]]) {
  add(`six skipped, verdicts '${visual}' '${equality}'`, six, visual, equality);
  add(`five skipped, verdicts '${visual}' '${equality}'`, five, visual, equality);
}

const driver = `set -u
step=$(cat out/verifier/checks-step.sh)
while IFS='|' read -r RESULTS VISUAL_RESULTS VISUAL EQUALITY; do
  ( set -e; eval "$step" ) >/dev/null 2>&1 </dev/null
  echo $?
done < out/verifier/checks-rows.txt
`;
fs.writeFileSync("out/verifier/checks-step.sh", script);
fs.writeFileSync("out/verifier/checks-rows.txt", rows.map((r) => [r.RESULTS, r.VISUAL_RESULTS, r.visual, r.equality].join("|")).join("\n") + "\n");
const run = spawnSync("bash", ["-c", driver], { encoding: "utf8", maxBuffer: 1 << 26, env: { ...process.env } });
const codes = run.stdout.trim().split("\n");
console.log(`needs: ${job.needs.join(", ")}`);
console.log(`combinations run: ${codes.length} of ${rows.length}; exit codes seen: ${[...new Set(codes)].sort().join(", ")}`);

const accepted = rows.filter((_row, i) => codes[i] === "0");
const summary = new Map();
for (const row of accepted) {
  const key = `visual='${row.visual}' equality='${row.equality}' [${row.VISUAL_RESULTS}]${row.label === "six" ? "" : ` (${row.label})`}`;
  summary.set(key, true);
}
console.log(`accepted (${summary.size}):`);
for (const key of summary.keys()) console.log(`  ${key}`);
