// Delta pass: the rows of ../evidence/jar-probe.cjs, asked of this head's check only (no JAR, no process).
// Also the image-path-under-home row of the requirement, and the glued quoted and `!import` rows it names.
// Usage: node check-only.cjs <worktree> <new scratch folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const Module = require("node:module");

const [worktree, base] = process.argv.slice(2, 4).map((item) => path.resolve(item));
const probe = path.join(__dirname, "..", "evidence", "jar-probe.cjs");
const source = fs.readFileSync(probe, "utf8");
const cut = source.indexOf("(async () => {\n  console.log(`jar=");
if (cut < 0) throw new Error("jar-probe.cjs changed: its run block was not found");
const run = `
(async () => {
  let refused = 0;
  const accepted = [];
  for (const row of rows) {
    const answer = await check(files, row.out, root);
    if (answer) refused += 1; else accepted.push(row.group + " | " + row.label);
  }
  console.log("rows=" + rows.length + " refused=" + refused + " accepted=" + accepted.length);
  accepted.forEach((label) => console.log("ACCEPTED " + label));
  for (const tag of ["<img:~/x.png>", "<img ~/x.png>", "<img src=~/x.png>"]) {
    const answer = await check(files, wrap(msg(tag)), root);
    console.log("image path under home " + tag + ": " + (answer ? "refused" : "ACCEPTED"));
  }
})();
`;
process.argv = [process.argv[0], probe, worktree, path.join(base, "no.jar"), base];
const script = new Module(probe);
script.filename = probe;
script.paths = Module._nodeModulePaths(worktree);
script._compile(source.slice(0, cut) + run, probe);
