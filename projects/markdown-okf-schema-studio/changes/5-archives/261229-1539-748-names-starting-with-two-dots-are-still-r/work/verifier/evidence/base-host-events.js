// Preload: compile the base's hostEvents.js in place of the worktree's, in memory only.
const fs = require("node:fs");
const path = require("node:path");
const Module = require("node:module");
const base = path.join(__dirname, "base", "out", "src", "session", "hostEvents.js");
const compile = Module.prototype._compile;
Module.prototype._compile = function (content, filename, ...rest) {
  if (filename.replace(/\\/g, "/").endsWith("/out/src/session/hostEvents.js")) {
    process.stderr.write("preload: base hostEvents.js in use\n");
    return compile.call(this, fs.readFileSync(base, "utf8"), filename, ...rest);
  }
  return compile.call(this, content, filename, ...rest);
};
