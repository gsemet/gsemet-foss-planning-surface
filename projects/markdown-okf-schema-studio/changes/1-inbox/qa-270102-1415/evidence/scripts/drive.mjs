// usage: node drive.mjs <worktree> <code.exe>|- <step.mjs>
// "launch" with a code.exe path starts an isolated VS Code; otherwise runs a step against it.
import { spawn } from "node:child_process";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import fs from "node:fs";
import path from "node:path";
const [w, code, step] = process.argv.slice(2);
const PORT = 9388;
const ws = w + "/out/qa/ws";
if (code !== "-") {
  const env = { ...process.env };
  for (const k of Object.keys(env)) if (/^(VSCODE_|ELECTRON_)/.test(k)) delete env[k];
  const child = spawn(code, [`--remote-debugging-port=${PORT}`, `--user-data-dir=${w}/out/qa/ud`, `--extensions-dir=${w}/out/qa/ext`, `--extensionDevelopmentPath=${w}`, "--disable-workspace-trust", "--skip-welcome", "--skip-release-notes", "--window-size=1500,950", ws], { detached: true, stdio: "ignore", env });
  child.unref();
  console.log("pid", child.pid);
  process.exit();
}
const { chromium } = createRequire(w + "/package.json")("playwright-core");
const browser = await chromium.connectOverCDP(`http://127.0.0.1:${PORT}`);
const page = browser.contexts()[0].pages().find((p) => p.url().includes("workbench"));
const sleep = (ms) => page.waitForTimeout(ms);
async function studio(timeout = 20000) {
  const end = Date.now() + timeout;
  while (Date.now() < end) {
    for (const f of page.frames()) {
      try {
        if (f.name() !== "active-frame") continue;
        const outer = await f.parentFrame()?.frameElement();
        if (outer && (await outer.isVisible()) && (await f.$("[data-line], .myst-toolbar, #toolbar"))) return f;
      } catch {}
    }
    await sleep(300);
  }
  throw new Error("no studio frame");
}
async function command(title) {
  await page.keyboard.press("F1");
  await page.waitForSelector(".quick-input-widget input", { state: "visible" });
  await page.keyboard.type(title);
  await sleep(700);
  await page.keyboard.press("Enter");
  await sleep(1500);
}
async function open(name, wait = 3500) {
  await command("View: Close All Editors");
  await page.keyboard.press("Control+p");
  await page.waitForSelector(".quick-input-widget input", { state: "visible" });
  await page.keyboard.type(name);
  await sleep(900);
  await page.keyboard.press("Enter");
  await sleep(wait);
  return studio();
}
// screenshot of the preview only, so no path of the window is shown
async function shot(file) {
  await page.locator("iframe.webview:visible").first().screenshot({ path: file });
}
const m = await import(pathToFileURL(path.resolve(step)));
try {
  await m.default({ page, studio, open, command, sleep, shot, ws, fs, path });
} catch (e) {
  console.log("STEP FAILED:", String(e.message).slice(0, 1500));
  process.exitCode = 1;
}
await browser.close();
process.exit();
