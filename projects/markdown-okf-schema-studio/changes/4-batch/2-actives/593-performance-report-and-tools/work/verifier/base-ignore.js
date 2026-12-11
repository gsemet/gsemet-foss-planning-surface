"use strict";
// Preload for the package-exclusion red run: every read of .vscodeignore gives the file of origin/main.
// Usage: node -r base-ignore.js --test ... (STUDIO_WORKTREE names the worktree). Writes nothing.
const { execFileSync } = require("node:child_process");
const fs = require("node:fs");

const base = execFileSync("git", ["show", "origin/main:.vscodeignore"], { cwd: process.env.STUDIO_WORKTREE, encoding: "utf8" });
const read = fs.readFileSync;
fs.readFileSync = function readFileSync(file, options) {
  if (String(file).endsWith(".vscodeignore")) return options ? base : Buffer.from(base);
  return read.apply(this, arguments);
};
