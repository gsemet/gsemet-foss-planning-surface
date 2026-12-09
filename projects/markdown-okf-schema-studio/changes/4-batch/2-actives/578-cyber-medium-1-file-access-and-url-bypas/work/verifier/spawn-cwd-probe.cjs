// Evidence 3 (Q5): does Node's shell-less spawn search the working folder before the PATH on Windows?
const cp = require("node:child_process");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const base = fs.mkdtempSync(path.join(os.tmpdir(), "spawn-probe-"));
const cwdDir = path.join(base, "cwd");
const pathDir = path.join(base, "onpath");
fs.mkdirSync(cwdDir);
fs.mkdirSync(pathDir);
fs.copyFileSync(process.execPath, path.join(cwdDir, "cwdprobe.exe"));
fs.copyFileSync(process.execPath, path.join(pathDir, "cwdprobe.exe"));
const run = (label, options) => {
  const result = cp.spawnSync("cwdprobe", ["-p", "process.execPath"], { shell: false, encoding: "utf8", ...options });
  const out = (result.stdout || "").trim();
  console.log(`${label}: ${result.error ? "error " + result.error.code : "started " + (out.startsWith(cwdDir) ? "FROM THE WORKING FOLDER" : out.startsWith(pathDir) ? "from the PATH folder" : out)}`);
};
const env = { ...process.env, PATH: pathDir + path.delimiter + process.env.PATH };
console.log("platform", process.platform, "node", process.version);
run("1. cwdprobe.exe in the cwd only (not on PATH)", { cwd: cwdDir });
run("2. cwdprobe.exe in the cwd and on PATH", { cwd: cwdDir, env });
run("3. cwdprobe.exe on PATH only, cwd elsewhere", { cwd: base, env });
// 4. the parent process's own working folder holds the program; the child's cwd option is elsewhere.
process.chdir(cwdDir);
run("4. cwdprobe.exe in the PARENT process's cwd only; cwd option elsewhere", { cwd: base });
process.chdir(os.tmpdir());
fs.rmSync(base, { recursive: true, force: true });
