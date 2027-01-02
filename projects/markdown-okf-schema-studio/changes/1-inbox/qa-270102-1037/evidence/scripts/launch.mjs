// usage: node launch.mjs <worktree> <code.exe> : starts an isolated VS Code with a CDP port
import { spawn } from "node:child_process";
const [w, code] = process.argv.slice(2);
const env = { ...process.env }; for (const k of Object.keys(env)) if (/^(VSCODE_|ELECTRON_)/.test(k)) delete env[k];
const child = spawn(code, ["--remote-debugging-port=9377", `--user-data-dir=${w}/out/qa/ud`, `--extensions-dir=${w}/out/qa/ext`, `--extensionDevelopmentPath=${w}`, "--disable-workspace-trust", "--skip-welcome", "--skip-release-notes", "--window-size=1500,950", `${w}/out/qa/ws`], { detached: true, stdio: "ignore", env });
child.unref(); console.log("pid", child.pid);
