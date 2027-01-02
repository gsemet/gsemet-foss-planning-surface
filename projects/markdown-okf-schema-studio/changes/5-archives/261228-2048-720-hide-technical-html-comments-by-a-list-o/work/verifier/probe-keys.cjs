// Verifier probe (C9): takes the list out of one cache key at a time, on a throwaway copy of the
// compiled output (<worktree>/out/vf-mut, ignored by git, removed at the end), and runs only the
// C9 tests of that key: each must fail. No source file is changed.
// Run: node probe-keys.cjs <worktree>
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync } = require("node:child_process");
const { pathToFileURL } = require("node:url");

const root = path.resolve(process.argv[2]);
const copy = path.join(root, "out/vf-mut");
const patches = pathToFileURL(path.join(root, "scripts/register-myst-patches.mjs")).href;

const cases = [
  ["chunk cache key", "src/core/render/incrementalRender.js", "\\0${hiddenKey}\\0", "\\0\\0",
    "test/core/render/hiddenComments.test.js", "CR-720 C9: the chunk cache"],
  ["placement pageKey", "src/core/comments/inFilePlacement.js", "\\u0000${hidden}\\u0000", "\\u0000\\u0000",
    "test/core/render/hiddenComments.test.js", "CR-720 C9: a page held"],
  ["shared render key", "src/session/sharedRenders.js", "key.hiddenComments,", "",
    "test/session/sharedRenders.test.js", "CR-720 C9"],
  ["comparison baseline key", "src/session/features/incomingChanges.js", " || state.baseline.hidden !== hidden", "",
    "test/session/reviewReqIncoming.requirements.test.js", "CR-720 C9"],
];

function run(file, pattern) {
  const result = spawnSync(process.execPath, ["--import", patches, "--test", `--test-name-pattern=${pattern}`, path.join(copy, file)],
    { cwd: root, encoding: "utf8" });
  const count = (name) => Number(new RegExp(`${name} (\\d+)`).exec(result.stdout)?.[1] ?? NaN);
  return { exit: result.status, pass: count("pass"), fail: count("fail") };
}

fs.rmSync(copy, { recursive: true, force: true });
try {
  for (const folder of ["src", "test"]) fs.cpSync(path.join(root, "out", folder), path.join(copy, folder), { recursive: true });
  for (const [name, source, from, to, test, pattern] of cases) {
    const target = path.join(copy, source);
    const text = fs.readFileSync(target, "utf8");
    const found = text.includes(from);
    const before = run(test, pattern);
    fs.writeFileSync(target, text.replace(from, to));
    const after = run(test, pattern);
    fs.writeFileSync(target, text);
    console.log(`${name}: mutated=${found} with key ${JSON.stringify(before)} | without key ${JSON.stringify(after)}`);
  }
} finally {
  fs.rmSync(copy, { recursive: true, force: true });
}
