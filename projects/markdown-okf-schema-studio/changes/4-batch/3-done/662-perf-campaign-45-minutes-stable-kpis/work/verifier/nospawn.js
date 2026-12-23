// Preload for the argument check: any attempt to start a process is reported and refused.
"use strict";
const childProcess = require("node:child_process");
for (const name of ["spawn", "spawnSync", "exec", "execSync", "execFile", "execFileSync", "fork"]) {
  childProcess[name] = () => {
    console.error(`verifier: child_process.${name} was called`);
    process.exit(99);
  };
}
