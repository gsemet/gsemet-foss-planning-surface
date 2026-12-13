"use strict";
// What the changed test cases assert, asked of the base's code (origin/main), loaded in memory.
// Usage: node base-red.js <worktree>
const { execFileSync } = require("node:child_process");
const path = require("node:path");
const Module = require("node:module");

const worktree = process.argv[2];
const esbuild = require(require.resolve("esbuild", { paths: [worktree] }));
const git = (...args) => execFileSync("git", args, { cwd: worktree, encoding: "utf8", stdio: ["ignore", "pipe", "ignore"] });
const base = (file) => {
  const id = path.join(worktree, "out", "test", file.replace(/^test\//, "").replace(/\.ts$/, ".js"));
  const loaded = new Module(id);
  loaded.filename = id;
  loaded.paths = Module._nodeModulePaths(worktree);
  loaded._compile(esbuild.transformSync(git("show", `origin/main:${file}`), { loader: "ts", format: "cjs" }).code, id);
  return loaded.exports;
};

console.log("base", git("rev-parse", "origin/main").trim());
for (const file of ["test/integration/perfCampaign.ts", "test/probe/perfComplexDocument.ts"]) {
  let present = true;
  try { git("cat-file", "-e", `origin/main:${file}`); } catch { present = false; }
  console.log(`${file} at base: ${present ? "present" : "absent"}`);
}
try {
  console.log("runnerArgs --campaign-only:", JSON.stringify(base("test/shared/runnerArgs.ts").parseRunnerArgs(["--campaign-only", "--run", "x"], {})));
} catch (error) {
  console.log("runnerArgs --campaign-only throws:", error.message);
}
const watchdog = base("test/shared/hangWatchdog.ts");
const environment = { STUDIO_REAL_INPUT_SCENARIO: "perf-complex" };
console.log(`hangWatchdog real-input budget for perf-complex: ${watchdog.stepBudgetMs("real-input", environment)} ms, `
  + `launch deadline ${watchdog.launchDeadlineMs(environment)} ms`);
console.log(`reportPaths reads STUDIO_PERF_CAMPAIGN_RUN at base: ${git("show", "origin/main:test/reportPaths.ts").includes("STUDIO_PERF_CAMPAIGN_RUN")}`);
console.log(`base justfile has a perf-campaign recipe: ${/^perf-campaign\b/m.test(git("show", "origin/main:justfile"))}`);
console.log(`base .vscodeignore excludes docs/performance/**: ${git("show", "origin/main:.vscodeignore").split(/\r?\n/).includes("docs/performance/**")}`);
