"use strict";
// usage: node bundle.js <worktree> <entry> <outfile>
const path = require("node:path");

const [worktree, entry, outfile] = process.argv.slice(2);
const modules = path.join(path.resolve(worktree), "node_modules");
require(path.join(modules, "esbuild")).buildSync({
  entryPoints: [path.resolve(entry)],
  outfile: path.resolve(outfile),
  bundle: true,
  platform: "node",
  format: "cjs",
  nodePaths: [modules],
  logLevel: "warning",
});
