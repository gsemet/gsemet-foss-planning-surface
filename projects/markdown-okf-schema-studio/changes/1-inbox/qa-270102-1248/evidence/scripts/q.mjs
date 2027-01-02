// usage: node q.mjs <worktree> <step.mjs> : runs a step against the running window
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";
import fs from "node:fs";
import path from "node:path";
const [w, step, ...args] = process.argv.slice(2);
const { chromium } = createRequire(w + "/package.json")("playwright-core");
const browser = await chromium.connectOverCDP("http://127.0.0.1:9388");
const page = browser.contexts()[0].pages().find((p) => p.url().includes("workbench"));
const ws = w + "/out/qa/ws";
const sleep = (ms) => page.waitForTimeout(ms);
// all visible Studio frames, left to right
async function frames() {
  const out = [];
  for (const f of page.frames()) {
    try {
      const el = await f.frameElement();
      if ((await el.getAttribute("id")) !== "active-frame") continue;
      const outer = await f.parentFrame().frameElement();
      if (await outer.isVisible() && await f.$("[data-line]")) out.push({ f, x: (await outer.boundingBox()).x });
    } catch {}
  }
  return out.sort((a, b) => a.x - b.x).map((o) => o.f);
}
async function studio() {
  for (let i = 0; i < 60; i++) { await sleep(300); const fs_ = await frames(); if (fs_.length) return fs_[fs_.length - 1]; }
  throw new Error("no studio frame");
}
async function command(title) {
  await page.keyboard.press("F1");
  await page.waitForSelector(".quick-input-widget input", { state: "visible" });
  await page.keyboard.type(title); await sleep(700); await page.keyboard.press("Enter"); await sleep(1500);
}
async function openText(name) {
  const row = page.locator(".explorer-folders-view .monaco-list-row", { hasText: name }); if (await row.count()) { await row.first().dblclick(); await sleep(2000); return; }
  await page.keyboard.press("Control+p"); await page.waitForSelector(".quick-input-widget input", { state: "visible" });
  await page.keyboard.type(name); await sleep(800); await page.keyboard.press("Enter"); await sleep(1500);
}
async function openStudio(name) { await openText(name); await command("Open in Studio at This Line"); await sleep(2000); }
async function closeAll() { await command("View: Revert and Close Editor"); await command("View: Close All Editor Groups"); }
const read = (n) => fs.readFileSync(path.join(ws, n), "utf8");
const save = async () => { await sleep(800); await page.keyboard.press("Control+s"); await sleep(1500); };
const shot = async (name, dir) => page.locator("iframe.webview:visible").last().screenshot({ path: path.join(dir, name) });
const edit = async (f, on = true) => { const b = f.getByRole("button", { name: "Toggle edit mode" }).first(); const p = await b.getAttribute("aria-pressed"); if ((p === "true") !== on) await b.click(); await sleep(1200); };
const m = await import(pathToFileURL(path.resolve(step)));
try { await m.default({ page, frames, studio, command, openText, openStudio, closeAll, read, save, sleep, shot, edit, ws, args }); }
catch (e) { console.log("STEP FAILED:", String(e.message).slice(0, 1500)); process.exitCode = 1; }
await browser.close();
process.exit();
