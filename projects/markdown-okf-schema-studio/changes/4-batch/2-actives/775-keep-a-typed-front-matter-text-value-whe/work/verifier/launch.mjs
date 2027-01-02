// usage: node launch.mjs <extension worktree> <run dir> <port> <theme>
// Starts an isolated VS Code with a CDP port on a new workspace and waits for it to exit.
import { spawn } from "node:child_process";
import fs from "node:fs";

const [ext, run, port, theme] = process.argv.slice(2);
const code = "C:/Users/gaeta/Projets/markdown-okf-schema-studio/.vscode-test/vscode-win32-x64-archive-1.151.0/Code.exe";
fs.rmSync(run, { recursive: true, force: true });
fs.mkdirSync(`${run}/ud/User`, { recursive: true });
fs.mkdirSync(`${run}/ext`, { recursive: true });
fs.mkdirSync(`${run}/ws`, { recursive: true });
fs.writeFileSync(`${run}/ud/User/settings.json`, JSON.stringify({
  "workbench.editorAssociations": { "*.md": "markdown-okf-schema-studio.editor" },
  "workbench.colorTheme": theme,
  "window.commandCenter": false,
  "window.restoreWindows": "none",
  "workbench.startupEditor": "none",
  "workbench.secondarySideBar.defaultVisibility": "hidden",
  "chat.disableAIFeatures": true,
  "files.autoSave": "off",
  "update.mode": "none",
  "git.openRepositoryInParentFolders": "never",
  "telemetry.telemetryLevel": "off",
}, null, 2));
const doc = ["---", "title: Release notes", "summary: Short text", "owner: Bob", 'version: "1.0"', "tags:",
  "  - alpha", "  - beta", "meta:", "  team: docs", "count: 3", "note:", "---", "", "# Demo", "", "Body.", ""];
fs.writeFileSync(`${run}/ws/fm.md`, doc.join("\n"));

const env = { ...process.env };
for (const key of Object.keys(env)) if (/^(VSCODE_|ELECTRON_)/.test(key)) delete env[key];
const child = spawn(code, [`--remote-debugging-port=${port}`, `--user-data-dir=${run}/ud`,
  `--extensions-dir=${run}/ext`, `--extensionDevelopmentPath=${ext}`, "--disable-workspace-trust",
  "--skip-welcome", "--skip-release-notes", `${run}/ws`], { stdio: "ignore", env });
console.log("pid", child.pid);
child.on("exit", (status) => console.log("VS Code exited", status));
