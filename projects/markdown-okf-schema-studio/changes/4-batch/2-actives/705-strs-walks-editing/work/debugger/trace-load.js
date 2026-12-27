// Preload: logs the console, page errors and failed requests of every walk page.
"use strict";
const path = require("node:path");
const W = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-705";
const { chromium } = require(path.join(W, "node_modules/playwright-core"));
const launch = chromium.launch.bind(chromium);
chromium.launch = async (...args) => {
  const browser = await launch(...args);
  console.log("browser", browser.version());
  const newContext = browser.newContext.bind(browser);
  browser.newContext = async (...options) => {
    const context = await newContext(...options);
    context.on("page", (page) => {
      page.on("request", (r) => console.log("request", r.url().slice(0, 160)));
      setTimeout(async () => { try { console.log("dom", (await page.evaluate(() => document.body.innerText + " | " + document.body.className)).slice(0, 600)); } catch (e) { console.log("dom-error", e.message); } }, 15000);
      page.on("console", (m) => console.log("console", m.type(), m.text().slice(0, 300)));
      page.on("pageerror", (e) => console.log("pageerror", String(e).slice(0, 300)));
      page.on("requestfailed", (r) => console.log("requestfailed", r.url().slice(0, 200), r.failure()?.errorText));
      page.on("response", (r) => { if (r.status() >= 400) console.log("status", r.status(), r.url().slice(0, 200)); });
    });
    return context;
  };
  return browser;
};
