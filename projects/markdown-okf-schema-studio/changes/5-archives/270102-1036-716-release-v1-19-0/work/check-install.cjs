// Runs installVsix of the worktree's acceptanceRunner.ts once. Usage: <worktree> <Code.exe> <vsix> <scratch dir>.
const fs = require("node:fs");
const path = require("node:path");

const [worktree, executable, vsix, scratch] = process.argv.slice(2);
const esbuild = require(path.join(worktree, "node_modules", "esbuild"));
const source = path.join(worktree, "test", "integration", "acceptanceRunner.ts");
const outfile = path.join(scratch, "runner.cjs");

esbuild.buildSync({
  stdin: {
    contents: `${fs.readFileSync(source, "utf8")}\nexport { installVsix };`,
    resolveDir: path.dirname(source),
    loader: "ts",
  },
  bundle: true,
  platform: "node",
  format: "cjs",
  outfile,
  external: ["@vscode/test-electron", "playwright-core", "esbuild"],
  logLevel: "error",
});

process.env.NODE_PATH = path.join(worktree, "node_modules");
require("node:module").Module._initPaths();
const directories = { extensionsDirectory: path.join(scratch, "extensions"), userDataDirectory: path.join(scratch, "user-data") };
fs.mkdirSync(directories.extensionsDirectory, { recursive: true });
const installed = require(outfile).installVsix(executable, vsix, directories);
console.log("installed:", path.basename(installed));
