// Preload (CR-705): the walks' Chromium with the Linux editing behaviour of Blink, on any OS.
// UNIX_EDITING=0 keeps the launch as it is (control).
"use strict";
const path = require("node:path");
const W = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-705";
const { chromium } = require(path.join(W, "node_modules/playwright-core"));
const launch = chromium.launch.bind(chromium);
chromium.launch = (options = {}) => launch({ ...options,
  args: [...(options.args ?? []), ...(process.env.UNIX_EDITING === "0" ? [] : ["--blink-settings=editingBehaviorType=2"])] });
// CPU_RATE=N slows the page N times (a CI runner is slower than this PC).
if (process.env.CPU_RATE) {
  const patched = chromium.launch;
  chromium.launch = async (...args) => {
    const browser = await patched(...args);
    const newContext = browser.newContext.bind(browser);
    browser.newContext = async (...options) => {
      const context = await newContext(...options);
      context.on("page", async (page) => {
        const session = await context.newCDPSession(page);
        await session.send("Emulation.setCPUThrottlingRate", { rate: Number(process.env.CPU_RATE) }).catch(() => undefined);
      });
      return context;
    };
    return browser;
  };
}
// LOG=1 prints, for each mouse press, move and release, the pointer against the "first" cell's text line.
if (process.env.LOG) {
  const patched = chromium.launch;
  chromium.launch = async (...args) => {
    const browser = await patched(...args);
    const newContext = browser.newContext.bind(browser);
    browser.newContext = async (...options) => {
      const context = await newContext(...options);
      context.on("page", (page) => page.on("console", (m) => { if (m.text().startsWith("DBG")) console.log(m.text()); }));
      await context.addInitScript(() => {
        const say = (event) => {
          const cell = [...document.querySelectorAll("#sphinx-myst-preview-content td")].find((td) => td.textContent.trim() === "first");
          if (!cell) return;
          const range = document.createRange();
          range.selectNodeContents(cell);
          const line = range.getClientRects()[0];
          const s = getSelection();
          console.log(`DBG ${performance.now().toFixed(0)} ${event.type} x=${event.clientX.toFixed(1)} y=${event.clientY.toFixed(1)} "first" line ${line.top.toFixed(1)}-${line.bottom.toFixed(1)}`
            + ` hint=${document.documentElement.hasAttribute("data-sphinx-preview-toolbar-hint")}`
            + ` focus=${JSON.stringify((s.focusNode?.textContent ?? "").slice(0, 10))}:${s.focusOffset} length=${String(s).length} active=${document.activeElement?.tagName}`);
        };
        for (const type of ["mousedown", "mousemove", "mouseup", "copy", "keydown"]) addEventListener(type, say);
      });
      return context;
    };
    return browser;
  };
}
// RAF_DELAY=N makes every animation frame come N ms late (frames of a loaded CI runner).
if (process.env.RAF_DELAY) {
  const patched = chromium.launch;
  chromium.launch = async (...args) => {
    const browser = await patched(...args);
    const newContext = browser.newContext.bind(browser);
    browser.newContext = async (...options) => {
      const context = await newContext(...options);
      await context.addInitScript((delay) => {
        const frame = window.requestAnimationFrame.bind(window);
        window.requestAnimationFrame = (callback) => setTimeout(() => frame(callback), delay);
        window.cancelAnimationFrame = (id) => clearTimeout(id);
      }, Number(process.env.RAF_DELAY));
      return context;
    };
    return browser;
  };
}
