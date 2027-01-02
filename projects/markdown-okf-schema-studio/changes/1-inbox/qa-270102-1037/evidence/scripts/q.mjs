// usage: node q.mjs <worktree> <step.mjs> : runs a step against the running window
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import path from "node:path";
const [w, step] = process.argv.slice(2);
const { chromium } = createRequire(w + "/package.json")("playwright-core");
const browser = await chromium.connectOverCDP("http://127.0.0.1:9377");
const page = browser.contexts()[0].pages().find((p) => p.url().includes("workbench"));
const ws = w + "/out/qa/ws";
const sleep = (ms) => page.waitForTimeout(ms);
// the visible Studio frame
async function studio(timeout = 20000) {
  await sleep(300);
  const end = Date.now() + timeout;
  while (Date.now() < end) {
    for (const f of page.frames()) {
      try {
        if (!(await f.$("#toolbar, .myst-toolbar, [data-line], main, article"))) continue;
        const el = await f.frameElement(); const outer = await f.parentFrame()?.frameElement();
        if (f.name() === "active-frame" || (await el.getAttribute("id")) === "active-frame") {
          if (outer && (await outer.isVisible())) return f;
        }
      } catch {}
    }
    await sleep(300);
  }
  throw new Error("no studio frame");
}
async function open(name) {
  await page.locator(".explorer-folders-view .monaco-list-row", { hasText: name }).first().dblclick(); await sleep(3000);
  const tab = await page.locator(".tab.active").innerText(); if (!tab.includes(name)) throw new Error("open failed, active tab " + tab);
}
async function command(title) {
  await page.keyboard.press("F1");
  await page.waitForSelector(".quick-input-widget input", { state: "visible" });
  await page.keyboard.type(title); await sleep(700); await page.keyboard.press("Enter"); await sleep(1500);
}
async function shot(name, dir) {
  const el = page.locator(".webview.ready, iframe.webview").first();
  await page.locator("iframe.webview:visible").first().screenshot({ path: path.join(dir, name) });
}
const m = await import(pathToFileURL(path.resolve(step)));
try { await m.default({ page, studio, open, command, sleep, shot, ws }); }
catch (e) { console.log("STEP FAILED:", String(e.message).slice(0, 1500)); process.exitCode = 1; }
await browser.close();
process.exit();
