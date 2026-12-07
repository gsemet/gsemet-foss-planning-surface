// node refusals.cjs <worktree> <kpi.json of the heavy run>
// The compiled shipped page body on that report, with one field broken at a time.
const path = require("node:path");
const fs = require("node:fs");

const [worktree, file] = process.argv.slice(2);
const { perfPageBody } = require(path.join(worktree, "out", "test", "site", "perfPage.js"));
const real = () => JSON.parse(fs.readFileSync(file, "utf8"));

const cases = {
  "commit is a number": (r) => (r.commit = 1),
  "runId is a number": (r) => (r.runId = 1),
  "startedAt is absent": (r) => delete r.startedAt,
  "machine is absent": (r) => delete r.machine,
  "machine.os is a number": (r) => (r.machine.os = 1),
  "machine.cpus is a text": (r) => (r.machine.cpus = "4"),
  "launches is a text": (r) => (r.launches = "3"),
  "title is a number": (r) => (r.kpis[0].title = 1),
  "requirement is absent": (r) => delete r.kpis[0].requirement,
  "ratio is a text": (r) => (r.kpis[0].ratio = "0.4"),
  "met is a text": (r) => (r.kpis[0].met = "yes"),
  "a KPI listed twice": (r) => r.kpis.push({ ...r.kpis[0] }),
};
for (const [name, break_] of Object.entries(cases)) {
  const report = real();
  break_(report);
  try {
    perfPageBody(report, undefined);
    console.log(`${name} -> ACCEPTED`);
  } catch (error) {
    console.log(`${name} -> ${error.message}`);
  }
}

const report = real();
report.kpis[0].medianMs = 17.456789;
report.kpis[0].title = "<b>t</b>";
const body = perfPageBody(report, undefined);
console.log("first row, three-plus decimals and a title with <:", body.split("\n").find((line) => line.startsWith("<tr><td>")));
