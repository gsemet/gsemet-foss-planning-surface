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
