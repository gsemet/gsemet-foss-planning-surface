// Proof that the CR-526 tests fail without the fix. It changes only compiled files under `out/`
// (never a source of the worktree), runs the tests, and restores each compiled file.
// Run from the worktree root after `npm run compile`: node <this file>
"use strict";
const { execFileSync, spawnSync } = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");

const root = process.cwd();
const esbuild = require(path.join(root, "node_modules", "esbuild"));
const SOURCES = [
  "src/core/render/mystNormalize.ts",
  "src/core/render/mystRenderer.ts",
  "src/core/render/mystTypes.ts",
  "src/core/render/renderPipeline.ts",
  "src/session/features/plantUml.ts",
  "src/session/features/rendering.ts",
];
const TESTS = [
  "out/test/core/render/plantUmlFile.test.js",
  "out/test/core/render/renderPipeline.test.js",
  "out/test/node-services/renderWorker.test.js",
  "out/test/session/diagReq.plantuml.requirements.test.js",
];
const compiled = (source) => path.join(root, "out", source.replace(/\.ts$/u, ".js"));

function run(label) {
  const done = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=spec", ...TESTS],
    { cwd: root, encoding: "utf8" });
  const lines = done.stdout.split(/\r?\n/u);
  const failed = [...new Set(lines.filter((line) => /^\s*✖ /u.test(line) && !/failing tests/u.test(line))
    .map((line) => line.replace(/ \([\d.]+ms\)$/u, "").trim()))];
  const counts = lines.filter((line) => /^ℹ (tests|pass|fail) /u.test(line)).join(", ");
  console.log(`\n== ${label}: ${counts}`);
  for (const line of failed) console.log(`   ${line}`);
}

function withCompiled(files, label) {
  const saved = new Map(files.map(([source]) => [source, fs.readFileSync(compiled(source), "utf8")]));
  try {
    for (const [source, text] of files) fs.writeFileSync(compiled(source), text);
    run(label);
  } finally {
    for (const [source, text] of saved) fs.writeFileSync(compiled(source), text);
  }
}

run("head");

const base = SOURCES.map((source) => {
  const text = execFileSync("git", ["show", `860e9424:${source}`], { cwd: root, encoding: "utf8" });
  const out = esbuild.transformSync(text, { loader: "ts", format: "cjs", target: "es2022", platform: "node" });
  return [source, out.code];
});
withCompiled(base, "base sources (860e9424), new tests");

const RENDERING = "src/session/features/rendering.ts";
const rendering = fs.readFileSync(compiled(RENDERING), "utf8");
const CALL = "manager.plantUml.rememberRenderBases(preview, result.stage);";
const without = rendering.replace(CALL, "");
if (without === rendering) throw new Error("call not found");
function movedBefore(anchor) {
  const index = without.indexOf(anchor);
  if (index < 0 || without.indexOf(anchor, index + 1) >= 0) throw new Error(`anchor not unique: ${anchor}`);
  return `${without.slice(0, index)}${CALL}\n        ${without.slice(index)}`;
}
const mutations = [
  ["call removed", without],
  ["moved after the post", movedBefore("manager.plantUml.scheduleDeferredWork(preview, result);")],
  ["moved just before the second isShowable check", (() => {
    const second = "if (!this.isShowable(preview, result)) {";
    const index = without.lastIndexOf(second);
    return `${without.slice(0, index)}${CALL}\n        ${without.slice(index)}`;
  })()],
  ["moved between the two awaits", movedBefore("const plantUmlRenderer = ")],
  ["moved before both awaits", movedBefore("const context = this.runtimeContext(")],
];
for (const [label, text] of mutations) withCompiled([[RENDERING, text]], label);

const MANAGER = "src/session/previewManager.ts";
const manager = fs.readFileSync(compiled(MANAGER), "utf8");
const noClear = manager.replace("session.plantUml.issuedIds.clear();", "");
if (noClear === manager) throw new Error("clear not found");
withCompiled([[MANAGER, noClear]], "document switch keeps the issued ids");

run("head, restored");
