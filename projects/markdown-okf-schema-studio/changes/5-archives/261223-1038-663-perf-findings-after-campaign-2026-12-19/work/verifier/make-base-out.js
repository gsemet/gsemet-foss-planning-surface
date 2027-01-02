// Makes <worktree>/out/verify-base: the compiled head tests over the compiled sources, with the three
// changed sources replaced by the base commit's (read with `git show`; no file of the worktree is edited).
// usage (from the worktree): node make-base-out.js <base sha>
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const { createRequire } = require("node:module");

const root = process.cwd();
const esbuild = createRequire(path.join(root, "package.json"))("esbuild");
const base = process.argv[2];
const target = path.join(root, "out", "verify-base");
fs.rmSync(target, { recursive: true, force: true });
for (const folder of ["src", "test"]) fs.cpSync(path.join(root, "out", folder), path.join(target, folder), { recursive: true });
for (const file of ["src/core/mapping/rawCopyTree", "src/page/modules/commentPlanMemory", "src/page/modules/commentCompose"]) {
  const source = execFileSync("git", ["show", `${base}:${file}.ts`], { cwd: root, encoding: "utf8" });
  const out = esbuild.transformSync(source, { loader: "ts", format: "cjs", target: "node22" }).code;
  const written = path.join(target, `${file}.js`);
  const head = fs.readFileSync(written, "utf8");
  fs.writeFileSync(written, out);
  console.log(`${file}.js: head ${head.length} chars, base ${out.length} chars`);
}
