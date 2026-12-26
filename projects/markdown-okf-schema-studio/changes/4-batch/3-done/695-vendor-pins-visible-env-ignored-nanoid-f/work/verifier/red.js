// Verifier probe. Runs only the CR's new or changed tests, compiled at the head, inside the scratch
// checkout of the base, against several states of its configuration files.
// Usage: node red.js <scratch base checkout> <CR worktree at the head>
const fs = require("node:fs");
const path = require("node:path");
const { spawnSync, execFileSync } = require("node:child_process");

const [base, head] = process.argv.slice(2).map((p) => path.resolve(p));
const show = (rev, file) => execFileSync("git", ["-C", head, "show", `${rev}:${file}`], { encoding: "utf8", maxBuffer: 1e8 });
const config = [".gitattributes", ".gitignore", ".vscodeignore"];
const HEAD = "66a494917dc167c2d1480695fba8b64b95a9795c";
const BASE = "f9f3f08b56655dcfc823715423e16ae850d16665";
const headIgnore = show(HEAD, ".vscodeignore").split("\n");

const runs = [
  ["out/test/build/repositoryFiles.test.js", null],
  ["out/test/security/builtPackage.test.js", "no \\.env file"],
  ["out/test/security/package-contract.test.js", "vscodeignore|VSIX"],
];
const states = {
  "base configuration files": () => config.forEach((f) => fs.writeFileSync(path.join(base, f), show(BASE, f))),
  "head configuration files (control)": () => config.forEach((f) => fs.writeFileSync(path.join(base, f), show(HEAD, f))),
  "head, .vscodeignore without **/.env": () => fs.writeFileSync(path.join(base, ".vscodeignore"), headIgnore.filter((l) => l.trim() !== "**/.env").join("\n")),
  "head, .vscodeignore without **/.env.*": () => fs.writeFileSync(path.join(base, ".vscodeignore"), headIgnore.filter((l) => l.trim() !== "**/.env.*").join("\n")),
};
for (const [state, apply] of Object.entries(states)) {
  apply();
  console.log(`\n######## ${state}`);
  for (const [file, pattern] of runs) {
    if (state.includes("without") && file.includes("repositoryFiles")) continue;
    const args = ["--test", "--test-reporter=spec", ...(pattern ? [`--test-name-pattern=${pattern}`] : []), file];
    const run = spawnSync(process.execPath, args, { cwd: base, encoding: "utf8", env: { ...process.env, NODE_PATH: path.join(head, "node_modules") }, maxBuffer: 1e8 });
    const lines = `${run.stdout}${run.stderr}`.split("\n");
    console.log(`--- ${file}${pattern ? ` [name: ${pattern}]` : ""}  exit=${run.status}`);
    for (const line of lines) if (/^\s*(✔|✖|ℹ (tests|pass|fail) )|AssertionError|must exclude|the package holds|is not ignored|without a diff|the diff has no|Cannot find module/.test(line)) console.log(line.slice(0, 200));
  }
}
execFileSync("git", ["-C", base, "checkout", "--", ...config]);
