// Usage: node measure.js <counted rounds>
// Env: CODE_DIR (VS Code 1.151.1 install), ROOT (short scratch folder holding t3/, vsix/{main,ref,head}.vsix,
//      harness/), PW (path of the playwright-core package), OUT (results file).
const { spawn, spawnSync } = require("node:child_process");
const fs = require("node:fs");
const os = require("node:os");
const net = require("node:net");
const path = require("node:path");
const { chromium } = require(process.env.PW);

const ROOT = process.env.ROOT;
const CODE = path.join(process.env.CODE_DIR, "Code.exe");
const CLI = path.join(process.env.CODE_DIR, "bin", "code.cmd");
const OUT = process.env.OUT;
const VERSIONS = ["main", "ref", "head"];
const CASES = ["side-early", "tab-early", "side-settled", "tab-settled"];
const NEEDLE = "Truthful, plain-text attribution is fine"; // last paragraph of the document
const env = { ...process.env };
for (const k of Object.keys(env)) if (/^(VSCODE_|ELECTRON_)/i.test(k)) delete env[k];
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const freeGB = () => +(os.freemem() / 2 ** 30).toFixed(2);
const freePort = () => new Promise((r) => {
  const s = net.createServer();
  s.listen(0, "127.0.0.1", () => { const p = s.address().port; s.close(() => r(p)); });
});
const count = (image) => spawnSync("tasklist", ["/FI", `IMAGENAME eq ${image}`, "/NH"], { encoding: "utf8" })
  .stdout.split(image).length - 1;
const PROFILE = {
  "chat.disableAIFeatures": true, "workbench.secondarySideBar.defaultVisibility": "hidden",
  "workbench.startupEditor": "none", "workbench.tips.enabled": false, "update.mode": "none",
  "update.showReleaseNotes": false, "extensions.ignoreRecommendations": true,
  "extensions.autoCheckUpdates": false, "extensions.autoUpdate": "off", "telemetry.telemetryLevel": "off",
  "workbench.enableExperiments": false, "git.openRepositoryInParentFolders": "never",
};

async function sample(id, version, kind) {
  while (freeGB() < 6) { console.log("waiting for memory", freeGB()); await wait(30000); }
  const dir = path.join(ROOT, "runs", id);
  fs.rmSync(dir, { recursive: true, force: true });
  const user = path.join(dir, "u"), ext = path.join(dir, "e");
  fs.mkdirSync(path.join(user, "User"), { recursive: true });
  fs.writeFileSync(path.join(user, "User", "settings.json"), JSON.stringify(PROFILE));
  const vsix = path.join(ROOT, "vsix", `${version}.vsix`);
  const inst = spawnSync(`"${CLI}" --user-data-dir "${user}" --extensions-dir "${ext}" --install-extension "${vsix}"`,
    { shell: true, env, encoding: "utf8" });
  if (inst.status !== 0) throw new Error("install failed " + inst.stderr);
  const port = await freePort();
  const record = { id, version, case: kind, freeGBAtLaunch: freeGB(), codeProcessesBefore: count("Code.exe") };
  const child = spawn(CODE, [
    `--user-data-dir=${user}`, `--extensions-dir=${ext}`, `--extensionDevelopmentPath=${path.join(ROOT, "harness")}`,
    "--disable-extension=vscode.npm", "--disable-extension=GitHub.copilot-chat", "--disable-updates",
    "--skip-welcome", "--skip-release-notes", "--disable-workspace-trust", `--remote-debugging-port=${port}`,
    "--remote-debugging-address=127.0.0.1", path.join(ROOT, "t3"),
  ], { env: { ...env, COLD_OUT: dir, COLD_CASE: kind.split("-")[0], COLD_WHEN: kind.split("-")[1] }, stdio: "ignore" });
  const exited = new Promise((r) => child.once("exit", r));
  let browser;
  try {
    const hostFile = path.join(dir, "host.json");
    const read = () => { try { return JSON.parse(fs.readFileSync(hostFile, "utf8")); } catch { return undefined; } };
    let host;
    for (let i = 0; i < 600; i++) {
      host = read();
      if (host?.commandDone || host?.error) break;
      await wait(200);
    }
    if (!host?.commandDone) throw new Error("no command: " + JSON.stringify(host));
    // Attach only once the page has had time to settle, so the debugger does not slow the open.
    await wait(12000);
    host = read();
    browser = await chromium.connectOverCDP(`http://127.0.0.1:${port}`);
    const found = [];
    for (const page of browser.contexts().flatMap((c) => c.pages())) {
      for (const frame of page.frames()) {
        const info = await frame.evaluate((needle) => ({
          has: !!document.body && document.body.innerText.includes(needle),
          workbench: !!document.querySelector(".monaco-workbench"),
          origin: performance.timeOrigin,
          fcp: performance.getEntriesByType("paint").find((e) => e.name === "first-contentful-paint")?.startTime ?? null,
          text: (document.body?.innerText ?? "").length,
        }), NEEDLE).catch(() => null);
        if (info && info.has && !info.workbench) found.push(info);
      }
    }
    if (found.length !== 1 || found[0].fcp === null) {
      const urls = browser.contexts().flatMap((c) => c.pages()).flatMap((p) => p.frames()).map((f) => f.url().slice(0, 40));
      throw new Error(`rendered frames: ${JSON.stringify(found)}; frames: ${JSON.stringify(urls)}; command ${host.commandDone - host.request} ms; worker ready ${host.readies[0] - host.request} ms`);
    }
    const f = found[0];
    record.fcpMs = Math.round(f.origin + f.fcp - host.request);
    record.pageCreatedMs = Math.round(f.origin - host.request);
    record.workerStartMs = host.workers.length ? host.workers[0] - host.request : null;
    record.workerReadyMs = host.readies.length ? host.readies[0] - host.request : null;
    record.commandDoneMs = host.commandDone - host.request;
    record.workersBeforeRequest = host.workersBeforeRequest;
    record.textLength = f.text;
  } catch (e) {
    record.error = String(e.message || e).slice(0, 400);
  } finally {
    await browser?.close().catch(() => {});
    fs.writeFileSync(path.join(dir, "quit"), "");
    const code = await Promise.race([exited, wait(40000).then(() => "timeout")]);
    // Only the process tree this script started, by PID.
    if (code === "timeout") { record.killed = true; spawnSync("taskkill", ["/PID", String(child.pid), "/T", "/F"]); }
    await wait(3000);
    try { fs.rmSync(dir, { recursive: true, force: true, maxRetries: 10, retryDelay: 1000 }); } catch {}
  }
  return record;
}

(async () => {
  const rounds = Number(process.argv[2] ?? 7);
  const results = [];
  // Round 0 warms the disk cache once per version and case; it is recorded but not counted.
  for (let round = 0; round <= rounds; round++) {
    for (const kind of CASES) {
      for (let i = 0; i < VERSIONS.length; i++) {
        const version = VERSIONS[(i + round) % VERSIONS.length];
        const r = await sample(`${round}-${kind}-${version}`, version, kind);
        r.round = round;
        results.push(r);
        console.log(JSON.stringify(r));
        fs.writeFileSync(OUT, JSON.stringify(results, null, 1));
      }
    }
  }
})();
