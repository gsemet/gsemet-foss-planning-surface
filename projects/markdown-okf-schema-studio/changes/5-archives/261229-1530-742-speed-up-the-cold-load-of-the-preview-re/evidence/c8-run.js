// Runs the one integration test of C8 in a real VS Code window, with a fresh profile.
// Env: CODE (Code.exe), REPO (compiled worktree), PROFILE (empty scratch folder).
const { spawn } = require("node:child_process");
const path = require("node:path");
const env = { ...process.env };
for (const k of Object.keys(env)) if (/^(VSCODE_|ELECTRON_)/i.test(k)) delete env[k];
const child = spawn(process.env.CODE, [
  `--user-data-dir=${path.join(process.env.PROFILE, "u")}`, `--extensions-dir=${path.join(process.env.PROFILE, "e")}`,
  `--extensionDevelopmentPath=${process.env.REPO}`,
  `--extensionTestsPath=${path.join(process.env.REPO, "out/test/integration/fileReads.test.js")}`,
  "--disable-updates", "--skip-welcome", "--skip-release-notes", "--disable-workspace-trust", "--disable-extensions",
], { env, stdio: "inherit" });
const timer = setTimeout(() => { console.log("timeout"); child.kill(); }, 120000);
child.once("exit", (code) => { clearTimeout(timer); console.log("exit code", code); });
