// Transpile (no type check, low memory) the files of a revision into a scratch folder.
// node build.js <worktree> <out> <rev>:<path>...   (a later entry overwrites an earlier one)
const cp = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");
const [worktree, out, ...specs] = process.argv.slice(2);
const esbuild = require(path.join(worktree, "node_modules", "esbuild"));
const git = (...args) => cp.execFileSync("git", ["-C", worktree, ...args], { maxBuffer: 1 << 28 });
let count = 0;
for (const spec of specs) {
  const [rev, ...folders] = spec.split(":");
  const files = git("ls-tree", "-r", "-z", "--name-only", rev, "--", ...folders).toString().split("\0").filter(Boolean);
  for (const file of files) {
    let data = git("show", `${rev}:${file}`);
    let target = path.join(out, file);
    if (file.endsWith(".ts") && !file.endsWith(".d.ts")) {
      data = esbuild.transformSync(data.toString(), { loader: "ts", format: "cjs", target: "es2022", sourcefile: file }).code;
      target = target.replace(/\.ts$/, ".js");
    }
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, data);
    count += 1;
  }
}
console.log(`written ${count} files`);
