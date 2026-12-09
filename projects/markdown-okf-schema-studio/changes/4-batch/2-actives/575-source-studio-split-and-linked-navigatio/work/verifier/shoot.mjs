// Usage: node shoot.mjs <label> <vsix> <outPng> [probe]
// Real VS Code window (CDP), throwaway profile under C:/okf-shot, neutral workspace folder "docs-demo".
import { createRequire } from "node:module";
import { cpSync, mkdirSync, rmSync, writeFileSync, readdirSync } from "node:fs";
import { spawn, spawnSync } from "node:child_process";
const require = createRequire("C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-13-CR-575/package.json");
const { chromium } = require("playwright-core");
const testElectron = require("@vscode/test-electron");
const [label, vsix, out, probe] = process.argv.slice(2);
const root = `C:/okf-shot/${label}`;
rmSync(root, { recursive: true, force: true });
const ws = `${root}/docs-demo`, user = `${root}/user`, ext = `${root}/ext`;
mkdirSync(ws, { recursive: true }); mkdirSync(`${user}/User/globalStorage`, { recursive: true }); mkdirSync(ext, { recursive: true });
const md = `# Deploy guide

This guide explains how to ship a release of the service. Read it once, then keep it open while you work.

## Before you start

- Check that the **main** branch is green.
- Tag the release candidate.
- Warn the support channel.

## Steps

1. Build the package.
2. Run the smoke tests.
3. Publish the release notes.

| Step | Owner | Duration |
| --- | --- | --- |
| Build | Release team | 10 min |
| Smoke tests | QA | 30 min |

## After the release

Watch the dashboards for an hour and close the release ticket.
`;
writeFileSync(`${ws}/deploy-guide.md`, md);
const settings = {
  "workbench.startupEditor": "none", "workbench.colorTheme": "Default Light Modern", "security.workspace.trust.enabled": false,
  "telemetry.telemetryLevel": "off", "update.mode": "none", "extensions.autoUpdate": false, "extensions.autoCheckUpdates": false,
  "editor.minimap.enabled": false, "workbench.editor.enablePreview": false, "window.commandCenter": false, "chat.disableAIFeatures": true,
  "workbench.layoutControl.enabled": false, "window.titleBarStyle": "custom", "breadcrumbs.enabled": false, "editor.wordWrap": "on",
  "workbench.statusBar.visible": false, "workbench.activityBar.location": "hidden", "workbench.secondarySideBar.defaultVisibility": "hidden",
  "window.zoomLevel": 0, "editor.fontSize": 14, "files.eol": "\n",
  "workbench.editorAssociations": { "*.md": "markdown-okf-schema-studio.editor" },
};
writeFileSync(`${user}/User/settings.json`, JSON.stringify(settings, null, 2));
writeFileSync(`${user}/User/globalStorage/storage.json`, JSON.stringify({ windowsState: { lastActiveWindow: { folder: `file:///C:/okf-shot/${label}/docs-demo`, uiState: { mode: 1, x: 24, y: 24, width: 1280, height: 720 } }, openedWindows: [] } }));
const code = await testElectron.downloadAndUnzipVSCode({ version: "1.147.0", cachePath: "C:/okf-shot/vscode" });
const [cli, ...cliArgs] = testElectron.resolveCliArgsFromVSCodeExecutablePath(code);
const q = (s) => `"${s}"`;
spawnSync([q(cli), ...cliArgs.map(q), "--user-data-dir", q(user), "--extensions-dir", q(ext), "--install-extension", q(vsix), "--force"].join(" "), { shell: true, stdio: "inherit" });
const env = { ...process.env }; for (const k of Object.keys(env)) if (/^(VSCODE_|ELECTRON_)/.test(k)) delete env[k];
const PORT = 9355;
const child = spawn(code, [`--force-device-scale-factor=${process.env.SCALE||1.5}`, "--disable-updates", "--skip-welcome", "--skip-release-notes", "--disable-workspace-trust", "--new-window",
  `--remote-debugging-port=${PORT}`, `--user-data-dir=${user}`, `--extensions-dir=${ext}`, ws, `${ws}/deploy-guide.md`], { stdio: "ignore", env });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let page, browser;
for (let i = 0; i < 60 && !page; i++) {
  try { browser = await chromium.connectOverCDP(`http://127.0.0.1:${PORT}`); page = browser.contexts()[0].pages().find((p) => p.url().includes("workbench")); } catch {}
  if (!page) await sleep(1000);
}
try {
  await page.waitForSelector(".monaco-workbench .part.editor", { timeout: 60000 });
  await sleep(8000);
  if (await page.locator(".part.sidebar").isVisible()) { await page.keyboard.press("Control+b"); await sleep(600); }
  const studio = async () => { for (const f of page.frames()) { try { if (await f.locator("#sphinx-myst-preview-content").count()) return f; } catch {} } return null; };
  console.log("size", JSON.stringify(await page.evaluate(() => [innerWidth, innerHeight, devicePixelRatio, screen.width, screen.height])));
  console.log("studio frame before split:", !!(await studio()));
  await page.screenshot({ path: out.replace(".png", "-prestate.png") });
  // Split Editor via the real command (keybinding of VS Code: Ctrl+\\) from the editor area.
  await page.locator(".editor-group-container .tab").first().click();
  await sleep(500);
  await page.keyboard.press("Control+\\");
  await sleep(6000);
  const info = await page.evaluate(() => [...document.querySelectorAll(".editor-group-container")].map((g) => g.querySelector(".tab")?.getAttribute("aria-label") ?? "?"));
  console.log("groups:", JSON.stringify(info));
  for (const f of page.frames()) { try { const n = await f.locator("[data-sphinx-preview-anchor], [title*='nchor']").count(); if (n) console.log("anchor-like in frame", f.url().slice(0, 40), n); } catch {} }
  if (probe) { const f = await studio(); console.log(await f.evaluate(() => [...document.querySelectorAll("button")].map((b) => (b.title || b.ariaLabel || b.textContent) + "|" + b.getAttribute("aria-pressed")).join("\n"))); }
  for (const f of page.frames()) { try { const b = f.locator('button[aria-label="Show view controls"], button[title="Show view controls"]'); if (await b.count()) { await b.first().click(); await sleep(800); } } catch {} }
  await sleep(1500);
  { const f = await studio(); console.log("studio inner", JSON.stringify(await f.evaluate(() => [innerWidth, innerHeight, document.documentElement.scrollWidth]))); console.log("webviews", JSON.stringify(await page.evaluate(() => [...document.querySelectorAll("webview, iframe.webview")].map((e) => { const r = e.getBoundingClientRect(); return [r.x, r.y, r.width, r.height]; })))); }
  await page.mouse.move(500, 700, { steps: 8 }); await sleep(800); await page.mouse.move(520, 650, { steps: 8 }); await sleep(800); await page.mouse.move(1000, 600, { steps: 8 }); await sleep(800); await page.mouse.move(1010, 640, { steps: 8 }); await sleep(800); await page.mouse.move(1000, 500, { steps: 8 }); await sleep(1500);
  await page.screenshot({ path: out });
} finally {
  await browser?.close().catch(() => {});
  spawnSync("taskkill", ["/PID", String(child.pid), "/T", "/F"], { stdio: "ignore" });
}
