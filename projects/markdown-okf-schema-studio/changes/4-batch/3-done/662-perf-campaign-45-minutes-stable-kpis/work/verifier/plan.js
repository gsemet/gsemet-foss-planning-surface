// Prints the launches a compiled campaign runner makes, with a stub machine: no window, no process.
//   node plan.js <out folder of a compiled checkout> [campaign arguments...]
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const [out, ...args] = process.argv.slice(2);
const runner = require(path.resolve(out, "test/integration/perfCampaign.js"));
const root = fs.mkdtempSync(path.join(os.tmpdir(), "verifier-plan-"));
const options = runner.parseCampaignArgs(args);
const launches = [];
const io = {
  root,
  fixtures: path.join(root, "no-fixtures"),
  now: () => new Date(Date.UTC(2026, 0, 1)),
  commit: () => ({ sha: "0".repeat(40), dirty: false }),
  machine: () => ({ cpu: "stub", logicalCores: 1, totalMemoryGB: 1, os: "stub", build: "1" }),
  waitQuiet: async () => 0,
  load: async () => 0,
  launch: (name, run) => {
    const { output, ...rest } = run;
    launches.push({ name, ...rest });
    return 0;
  },
  log: () => {},
};
runner.runPerfCampaign(options, io).then(() => {
  console.log(`budgetMinutes=${options.budgetMinutes} launches=${options.launches} maxWaitMinutes=${options.maxWaitMinutes}`);
  for (const l of launches) {
    console.log(`${l.name} size=${l.size} variant=${l.variant} session=${Boolean(l.session)} profile=${Boolean(l.profile)} journeys=${l.journeys.join(",")} rest=${JSON.stringify(l)}`);
  }
  fs.rmSync(root, { recursive: true, force: true });
});
