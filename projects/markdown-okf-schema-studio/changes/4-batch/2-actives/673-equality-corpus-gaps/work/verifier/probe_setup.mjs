// Verifier probe, run from the CR worktree: extracts the base (771f1f60), the head and a mutant
// (head with the base's editable-paragraph pattern) under out/verifier/ (ignored by git, removed
// after the verification) and compiles each with the worktree's TypeScript.
import { execFileSync, spawnSync } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";

const root = process.cwd();
const BASE = "771f1f60";
const HEAD = "462e7ae4a35dabd90b730eb52d62bfe29d8d4738";
const area = path.join(root, "out", "verifier");
fs.mkdirSync(area, { recursive: true });

const PROSE = (file) => fs.readFileSync(file, "utf8").split("\n").find((line) => line.startsWith("const PROSE ="));

for (const [name, rev] of [["base", BASE], ["head", HEAD], ["mutant", HEAD]]) {
  const tree = path.join(area, name);
  fs.rmSync(tree, { recursive: true, force: true });
  fs.mkdirSync(tree, { recursive: true });
  execFileSync("git", ["archive", "-o", `out/verifier/${name}.tar`, rev, "src", "test", "scripts", "docs", "package.json", "tsconfig.json"], { cwd: root });
  execFileSync("tar", ["-xf", `../${name}.tar`], { cwd: tree });
  fs.rmSync(path.join(area, `${name}.tar`));
  if (name === "mutant") {
    const file = path.join(tree, "test/page/editEqualityCorpus.ts");
    const basePattern = PROSE(path.join(area, "base", "test/page/editEqualityCorpus.ts"));
    const headPattern = PROSE(file);
    fs.writeFileSync(file, fs.readFileSync(file, "utf8").replace(headPattern, () => basePattern));
    console.log(`mutant: ${headPattern}\n     -> ${basePattern}`);
  }
  const tsc = spawnSync(process.execPath, [path.join(root, "node_modules/typescript/bin/tsc"), "-p", path.join(tree, "tsconfig.json")], { cwd: tree, encoding: "utf8" });
  console.log(`${name} (${rev.slice(0, 8)}): tsc exit ${tsc.status}`);
  if (tsc.status !== 0) console.log((tsc.stdout + tsc.stderr).split("\n").slice(0, 10).join("\n"));
}
