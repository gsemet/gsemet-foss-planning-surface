"use strict";
// Transpiles HEAD's source files and compares them with the compiled files in out/.
// usage: node out-matches-head.js <worktree> <file.ts>...
const path = require("node:path");
const fs = require("node:fs");
const { execFileSync } = require("node:child_process");
const root = path.resolve(process.argv[2]);
const ts = require(path.join(root, "node_modules", "typescript"));
const config = ts.getParsedCommandLineOfConfigFile(path.join(root, "tsconfig.json"), {},
  { ...ts.sys, onUnRecoverableConfigFileDiagnostic: () => {} });
for (const file of process.argv.slice(3)) {
  const source = execFileSync("git", ["-C", root, "show", `HEAD:${file}`], { encoding: "utf8" });
  const built = fs.readFileSync(path.join(root, "out", file.replace(/\.ts$/u, ".js")), "utf8");
  const made = ts.transpileModule(source, { compilerOptions: config.options, fileName: path.join(root, file) }).outputText;
  const strip = (text) => text.replace(/\r/gu, "").replace(/\n\/\/# sourceMappingURL=.*$/mu, "").trim();
  console.log(`${file}: ${strip(made) === strip(built) ? "same" : "DIFFERENT"}`);
}
