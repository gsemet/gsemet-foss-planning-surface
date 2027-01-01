// usage: node lockcmd.mjs <repo> <scratch folder>
// Checks the two lock statements of the PR body on copies of the base package.json and lock:
// the dated command gives the head lock; a plain install gives several copies of vega-util.
import { execFileSync, execSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const [repo, scratch] = process.argv.slice(2).map((p) => path.resolve(p));
const show = (rev, file) =>
  execFileSync("git", ["-C", repo, "show", `${rev}:${file}`], { encoding: "utf8", maxBuffer: 1 << 27 });
const head = JSON.parse(show("HEAD", "package-lock.json")).packages;
const isVega = (k) => /(^|\/)node_modules\/vega[^/]*$/.test(k);

for (const [label, extra] of [["dated", "--before=2026-12-30"], ["plain", ""]]) {
  const dir = path.join(scratch, `lock-${label}`);
  fs.mkdirSync(dir, { recursive: true });
  const pkg = JSON.parse(show("origin/main", "package.json"));
  pkg.dependencies.vega = "6.4.6";
  pkg.dependencies["vega-interpreter"] = "2.3.6";
  fs.writeFileSync(path.join(dir, "package.json"), `${JSON.stringify(pkg, null, 2)}\n`);
  fs.writeFileSync(path.join(dir, "package-lock.json"), show("origin/main", "package-lock.json"));
  execSync(`npm install --package-lock-only --ignore-scripts ${extra} --registry https://registry.npmjs.org/`, {
    cwd: dir,
    stdio: "pipe",
  });
  const lock = JSON.parse(fs.readFileSync(path.join(dir, "package-lock.json"), "utf8")).packages;
  const differ = [...new Set([...Object.keys(lock), ...Object.keys(head)])].filter(
    (k) => lock[k]?.version !== head[k]?.version,
  );
  console.log(label, "paths whose version differs from the head lock:", differ.length);
  for (const name of ["vega", "vega-util", "vega-scale", "vega-scenegraph"]) {
    const copies = Object.keys(lock).filter((k) => k.endsWith(`node_modules/${name}`));
    console.log(label, name, "copies", copies.length, "versions", [...new Set(copies.map((k) => lock[k].version))].join(" "));
  }
  console.log(label, "nested vega paths", Object.keys(lock).filter((k) => isVega(k) && /vega[^/]*\/node_modules\/vega/.test(k)).length);
}

// a fresh install of the three pins, no date: the same mix, to draw with
const mixed = path.join(scratch, "mixed");
fs.mkdirSync(mixed, { recursive: true });
fs.writeFileSync(
  path.join(mixed, "package.json"),
  JSON.stringify({ name: "mixed", private: true, dependencies: { vega: "6.4.6", "vega-interpreter": "2.3.6", "vega-lite": "6.5.0" } }),
);
execSync("npm install --ignore-scripts --no-audit --no-fund --registry https://registry.npmjs.org/", { cwd: mixed, stdio: "pipe" });
const m = JSON.parse(fs.readFileSync(path.join(mixed, "package-lock.json"), "utf8")).packages;
const utils = Object.keys(m).filter((k) => k.endsWith("node_modules/vega-util"));
console.log("mixed install vega-util copies", utils.length, "versions", [...new Set(utils.map((k) => m[k].version))].join(" "));
const times = JSON.parse(execSync("npm view vega time --json --registry https://registry.npmjs.org/", { cwd: mixed, encoding: "utf8" }));
console.log("vega 6.4.6 published", times["6.4.6"], "; 6.5.0 published", times["6.5.0"]);
