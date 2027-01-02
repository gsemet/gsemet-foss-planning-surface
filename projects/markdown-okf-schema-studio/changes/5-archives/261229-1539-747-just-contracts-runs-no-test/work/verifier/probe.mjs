// Verifier probe of CR-747: runs the real runner (head and base) and plain `node --test` on the same
// patterns, in a scratch project. Arguments: <worktree> <scratch folder>.
import { spawnSync, execFileSync } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";

const [worktree, scratch] = process.argv.slice(2).map((p) => path.resolve(p));
const base = path.join(scratch, "base");
const project = path.join(scratch, "project");
for (const dir of [base, project]) fs.rmSync(dir, { recursive: true, force: true });
const write = (root, name, text) => {
  fs.mkdirSync(path.dirname(path.join(root, name)), { recursive: true });
  fs.writeFileSync(path.join(root, name), text);
};
for (const name of ["node-test.mjs", "node-test-watch.mjs", "node-test-signals.mjs", "node-test-spec.mjs"])
  write(base, `scripts/${name}`, execFileSync("git", ["-C", worktree, "show", `origin/main:scripts/${name}`]));
write(base, "out/test/build/testSuitePatterns.test.js", fs.readFileSync(path.join(worktree, "out/test/build/testSuitePatterns.test.js")));

const testFile = (n) => `import * as fs from "node:fs";\nimport { test } from "node:test";\ntest("${n}", () => fs.writeFileSync(${JSON.stringify(path.join(project, "ran-"))} + "${n}", ""));\n`;
write(project, "scripts/register-myst-patches.mjs", "");
write(project, "t/a.test.mjs", testFile("a"));
write(project, "t/moved/b.test.mjs", testFile("b"));
write(project, "t/.hidden/h.test.mjs", testFile("h"));

const env = { ...process.env };
delete env.NODE_TEST_CONTEXT;
const ran = () => fs.readdirSync(project).filter((f) => f.startsWith("ran-")).map((f) => f.slice(4)).sort().join(",") || "-";
const clear = () => fs.readdirSync(project).filter((f) => f.startsWith("ran-")).forEach((f) => fs.rmSync(path.join(project, f)));
const clean = (s) => s.replaceAll(scratch, "<scratch>").replaceAll(scratch.replaceAll("\\", "/"), "<scratch>");
const run = (args) => {
  clear();
  const a = spawnSync(process.execPath, args, { cwd: project, env, encoding: "utf8", timeout: 60000 });
  const said = (a.stderr + a.stdout).split(/\r?\n/).filter((l) => /^node-test: no test file|^Could not find|^(ℹ|#) tests /.test(l));
  return `exit=${a.status} ran=${ran()} | ${clean(said.join(" ; "))}`;
};

const cases = [
  ["wrong extension", ["t/*.test.js"]],
  ["moved file, explicit path", ["t/b.test.mjs"]],
  ["moved folder, glob", ["old/**/*.test.mjs"]],
  ["one good, one wrong", ["t/a.test.mjs", "t/gone/*.test.mjs"]],
  ["two wrong, one good", ["x/*.mjs", "t/*.test.mjs", "y/*.mjs"]],
  ["matching glob", ["t/**/*.test.mjs"]],
  ["brace and **", ["{t,gone}/**/*.test.mjs"]],
  ["folder argument", ["t"]],
  ["backslashes", ["t\\*.test.mjs"]],
  ["absolute path", [path.join(project, "t/a.test.mjs")]],
  ["leading ./", ["./t/*.test.mjs"]],
  ["wrong letter case", ["T/*.test.mjs"]],
  ["dot folder", ["t/.hidden/*.test.mjs"]],
  ["extglob", ["t/@(a|z).test.mjs"]],
  ["option=value", ["--test-name-pattern=a", "t/a.test.mjs"]],
  ["option, separate value", ["--test-name-pattern", "a", "t/a.test.mjs"]],
];
for (const [what, patterns] of cases) {
  console.log(`## ${what}: ${JSON.stringify(patterns.map(clean))}`);
  console.log(`  head runner : ${run([path.join(worktree, "scripts/node-test.mjs"), "unit", ...patterns])}`);
  console.log(`  base runner : ${run([path.join(base, "scripts/node-test.mjs"), "unit", ...patterns])}`);
  console.log(`  node --test : ${run(["--test", "--test-reporter=tap", ...patterns])}`);
}
