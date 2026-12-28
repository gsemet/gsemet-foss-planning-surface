// Verifier probe of the real VS Code window: makes a made-up workspace (a throwaway git repository)
// under <worktree>/out/vf-vscode, starts one window of the downloaded VS Code with the extension of
// the worktree, runs probe-vscode.cjs in its extension host, and removes the folder. It stops only
// the process tree it started. Run: node probe-vscode-launch.cjs <worktree> <code.exe>
const path = require("node:path");
const fs = require("node:fs");
const net = require("node:net");
const { spawn, execFileSync } = require("node:child_process");

const root = path.resolve(process.argv[2]);
const code = path.resolve(process.argv[3]);
const base = path.join(root, "out", "vf-vscode");
const workspace = path.join(base, "notes");
const userData = path.join(base, "u");
const extensions = path.join(base, "e");
// Optional: another module to run in the window, more user settings (JSON) and a name for its logs.
const tests = path.resolve(__dirname, process.argv[4] || "probe-vscode.cjs");
const extraSettings = JSON.parse(process.argv[5] || "{}");
const name = process.argv[6] || "probe-vscode";
const log = path.join(__dirname, `${name}.log`);

const DOC = [
  "# Comments of a tool", "", "<!-- markspec:begin table -->", "", "A paragraph between the markers.", "",
  "<!-- markspec:end -->", "", "<!-- markspec:end-list -->", "", "<!-- a note for the reviewer -->", "",
  "<!-- TODO: cite the source -->", "", "The last paragraph <!-- markspec:inline --> ends here.", "",
];
const TOOLS = DOC.join("\r\n").replace("<!-- markspec:begin table -->", "<!-- toc -->").replace("<!-- markspec:end -->", "<!-- /toc -->")
  .replace("<!-- markspec:end-list -->", "<!-- toc -->").replace("<!-- markspec:inline -->", "<!-- toc -->");

const freePort = () => new Promise((resolve) => {
  const server = net.createServer().listen(0, "127.0.0.1", () => { const { port } = server.address(); server.close(() => resolve(port)); });
});

async function main() {
  fs.rmSync(base, { recursive: true, force: true, maxRetries: 20, retryDelay: 500 });
  fs.mkdirSync(workspace, { recursive: true });
  fs.mkdirSync(path.join(userData, "User"), { recursive: true });
  fs.mkdirSync(extensions, { recursive: true });
  fs.writeFileSync(path.join(workspace, "notes.md"), DOC.join("\r\n"));
  fs.writeFileSync(path.join(workspace, "tools.md"), TOOLS);
  fs.writeFileSync(path.join(workspace, "other.txt"), "another file\r\n");
  const git = (...args) => execFileSync("git", ["-C", workspace, "-c", "user.name=Reviewer", "-c", "user.email=reviewer@example.invalid", "-c", "core.autocrlf=false", "-c", "commit.gpgsign=false", "-c", "core.hooksPath=none", ...args]);
  git("init", "-q");
  git("config", "core.autocrlf", "false");
  git("config", "user.name", "Reviewer");
  git("config", "user.email", "reviewer@example.invalid");
  git("add", ".");
  git("commit", "-q", "-m", "fixture");

  // The test profile of the project (test/shared/testProfile.ts), compiled at the head.
  const profile = require(path.join(root, "out/test/shared/testProfile.js"));
  fs.writeFileSync(path.join(userData, "User", "settings.json"), JSON.stringify({
    ...profile.testProfileUserSettings(),
    "breadcrumbs.enabled": false,
    "window.commandCenter": false,
    "workbench.colorTheme": "Default Light Modern",
    "markdownOkfSchemaStudio.comments.authorName": "Reviewer",
    ...extraSettings,
  }, null, 2));

  const port = await freePort();
  const env = { ...process.env, STUDIO_CDP_PORT: String(port), VF_ROOT: root, VF_DIR: __dirname, VF_LOG: log };
  for (const key of Object.keys(env)) if (key.startsWith("VSCODE_") || key === "ELECTRON_RUN_AS_NODE") delete env[key];
  fs.writeFileSync(log, "");
  const child = spawn(code, [
    "--no-sandbox", "--disable-gpu-sandbox", "--disable-updates", "--skip-welcome", "--skip-release-notes",
    "--disable-workspace-trust", "--new-window", ...profile.testProfileLaunchArgs(),
    `--user-data-dir=${userData}`, `--extensions-dir=${extensions}`,
    `--extensionDevelopmentPath=${root}`, `--extensionTestsPath=${tests}`,
    `--remote-debugging-port=${port}`, "--remote-debugging-address=127.0.0.1", workspace,
  ], { env, stdio: ["ignore", "pipe", "pipe"] });
  const output = [];
  child.stdout.on("data", (chunk) => output.push(String(chunk)));
  child.stderr.on("data", (chunk) => output.push(String(chunk)));
  console.log(`started VS Code, pid ${child.pid}`);
  const deadline = setTimeout(() => {
    console.log(`deadline passed: stopping the tree of pid ${child.pid}`);
    try { execFileSync("taskkill", ["/PID", String(child.pid), "/T", "/F"]); } catch (error) { console.log(error.message); }
  }, 420000);
  const exit = await new Promise((resolve) => child.once("exit", resolve));
  clearTimeout(deadline);
  console.log(`VS Code exited ${exit}`);
  fs.writeFileSync(path.join(__dirname, `${name}-window.log`), output.join("").split(require("node:os").homedir()).join("<home>"));
  fs.rmSync(base, { recursive: true, force: true, maxRetries: 40, retryDelay: 500 });
}
main().catch((error) => { console.error(error); process.exit(1); });
