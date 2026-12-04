// CR-543 round 9: puts HEAD's version of the sources changed this round into out/, to see that the
// new tests fail on the previous code. `src/` is not touched; `npm run compile` restores out/.
// Usage: node r9-old-out.cjs <worktree>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const { createRequire } = require("node:module");
const WT = path.resolve(process.argv[2]);
const esbuild = createRequire(path.join(WT, "package.json"))("esbuild");
const changed = execFileSync("git", ["-C", WT, "diff", "--name-only", "HEAD", "--", "src"], { encoding: "utf8" })
  .split("\n").filter((file) => file.endsWith(".ts"));
for (const file of changed) {
  const previous = execFileSync("git", ["-C", WT, "show", `HEAD:${file}`], { encoding: "utf8" });
  const { code } = esbuild.transformSync(previous, { loader: "ts", format: "cjs", target: "node22", sourcefile: file });
  fs.writeFileSync(path.join(WT, "out", file.replace(/\.ts$/u, ".js")), code);
  console.log(`previous ${file}`);
}
