// Verifier before/after for CR-585: forced delays in compiled out/ files only.
// Run from the worktree root after `npm run compile`: node <this file> <force|mutate|clean> [case]
// "base" siblings are the HEAD~1 test sources transpiled next to the head's compiled tests.
import { execFileSync, spawnSync } from "node:child_process";
import * as fs from "node:fs";

const CASES = {
  video: {
    test: "test/site/videoGallery.browser.test",
    name: "loads no video file until a click",
    // The video response comes 1.5 s late.
    force: { file: "TEST", search: "response.end(fs.readFileSync(file));", replace: "if (file.endsWith('.webm')) setTimeout(() => response.end(fs.readFileSync(file)), 1500); else response.end(fs.readFileSync(file));" },
  },
  wikilink: {
    test: "test/session/toolbarReq.requirements.test",
    name: "one search per wikilink name runs at a time",
    // In the product's navigator: the second wikilink request reads the disk 100 ms late.
    force: { file: "out/src/session/previewNavigator.js", search: "const target = reference.value.slice(5);", replace: "if ((globalThis.__wikiCalls = (globalThis.__wikiCalls ?? 0) + 1) === 2) await new Promise((r) => setTimeout(r, 100));\n        const target = reference.value.slice(5);" },
  },
  missing: {
    test: "test/host/lifeReq.requirements.test",
    name: "a missing source that comes back renders again by itself",
    // In the product's render: every render takes 2 s more of real disk turns (no timer, which the test mocks).
    force: { file: "out/src/core/render/renderPipeline.js", search: "const documentDirectory = path.dirname(input.documentPath);", replace: "{ const end = process.hrtime.bigint() + 2000000000n; while (process.hrtime.bigint() < end) await require('node:fs').promises.stat(__filename); }\n    const documentDirectory = path.dirname(input.documentPath);" },
  },
};

const edit = (file, search, replace) => {
  const text = fs.readFileSync(file, "utf8");
  const count = text.split(search).length - 1;
  if (count !== 1) throw new Error(`${file}: expected one match, got ${count}: ${search}`);
  fs.writeFileSync(file, text.replace(search, () => replace));
};

const compile = () => execFileSync(process.execPath, ["node_modules/typescript/bin/tsc", "-p", "."], { stdio: "inherit" });

// The base source is compiled by the project's own tsc from a sibling file, removed right after.
const buildBase = (spec) => {
  const sibling = `${spec.test}.base.ts`;
  fs.writeFileSync(sibling, execFileSync("git", ["show", `HEAD~1:${spec.test}.ts`], { encoding: "utf8", maxBuffer: 1 << 26 }));
  try {
    compile();
  } finally {
    fs.rmSync(sibling);
  }
};

const run = (file, name) => {
  const result = spawnSync(process.execPath, ["--import", "./scripts/register-myst-patches.mjs", "--test", "--test-reporter=spec", `--test-name-pattern=${name}`, file],
    { encoding: "utf8", env: { ...process.env, STUDIO_REQUIRE_CHROMIUM: "1" }, timeout: 180_000, maxBuffer: 1 << 26 });
  const lines = `${result.stdout}${result.stderr}`.split(/\r?\n/u);
  const keep = lines.filter((line) => /^ *(✔|✖|ℹ (tests|pass|fail|skipped))|AssertionError|!== |actual:|expected:|timed out|Timeout/u.test(line));
  console.log(`  exit ${result.status}\n${keep.slice(0, 20).map((line) => `  ${line.slice(0, 220)}`).join("\n")}`);
};

const [mode, only] = process.argv.slice(2);
for (const [id, spec] of Object.entries(CASES)) {
  if (only && only !== id) continue;
  if (mode === "force") buildBase(spec);
  else compile();
  if (mode === "force") {
    const head = `out/${spec.test}.js`;
    const base = `out/${spec.test}.base.js`;
    if (spec.force.file === "TEST") for (const file of [head, base]) edit(file, spec.force.search, spec.force.replace);
    else edit(spec.force.file, spec.force.search, spec.force.replace);
    console.log(`== ${id}: BASE test (HEAD~1), forced`);
    run(base, spec.name);
    console.log(`== ${id}: HEAD test, forced`);
    run(head, spec.name);
    for (const file of [base, `${base}.map`]) fs.rmSync(file, { force: true });
  }
  if (mode === "mutate" && id === "wikilink") {
    // The product no longer shares a running search: the head test must still fail.
    edit("out/src/session/features/links.js", "if (existing)\n", "if (existing && false)\n");
    console.log("== wikilink: HEAD test, product mutated to one search per request");
    run(`out/${spec.test}.js`, spec.name);
  }
}
compile();
console.log("recompiled: forced files restored");
