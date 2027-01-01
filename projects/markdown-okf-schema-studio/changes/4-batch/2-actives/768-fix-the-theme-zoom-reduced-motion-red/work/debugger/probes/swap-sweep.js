// Replays the frame swap of VS Code's webview (pre/index.html), read from an installed VS Code and
// run unchanged in headless Chromium: two html assignments, the first page slow to load.
// Usage: node swap-race.js <worktree> <path of pre/index.html>
"use strict";
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");

const [worktree, indexPath] = process.argv.slice(2);
const { chromium } = require(path.join(worktree, "node_modules", "playwright-core"));

const source = fs.readFileSync(indexPath, "utf8");
const from = source.lastIndexOf("const options = data.options;", source.indexOf("const newDocument = toContentHtml(data);"));
const to = source.indexOf("unloadMonitor.onIframeLoaded(newFrame);", from);
const end = source.indexOf("}", to) + 1;
if (from < 0 || to < 0) throw new Error("the swap code was not found");
const swap = source.slice(from, end).replace("const newDocument = toContentHtml(data);", "const newDocument = data.html;");

const names = ["handleInnerKeydown", "handleInnerKeyup", "handleInnerScroll", "handleWheel", "handleInnerClick",
  "handleAuxClick", "handleMouseMove", "handleInnerDragStartEvent", "handleInnerDragEvent", "handleInnerDropEvent",
  "applyStyles", "perfMark"];
const host = `<!doctype html><html><body><script>
${names.map((name) => `const ${name} = () => {};`).join("\n")}
const ID = "probe", isSafari = false, isFirefox = false, initData = {};
const hostMessaging = { postMessage() {} }, unloadMonitor = { onIframeLoaded() {} }, lastFocusedElements = new WeakMap();
let firstLoad = true, loadTimeout, styleVersion = 0, pendingMessages = [];
const getActiveFrame = () => document.getElementById("active-frame");
const getPendingFrame = () => document.getElementById("pending-frame");
const assertIsDefined = (value) => { if (value === undefined || value === null) throw new Error("null"); return value; };
window.update = (data) => {
${swap}
};
</script></body></html>`;

const server = http.createServer((request, response) => {
  const url = new URL(request.url, "http://localhost");
  if (url.pathname === "/slow") {
    setTimeout(() => { response.setHeader("content-type", "text/javascript"); response.end(""); }, Number(url.searchParams.get("ms")));
    return;
  }
  response.setHeader("content-type", "text/html");
  response.end(url.pathname === "/fake.html" ? "<!DOCTYPE html><html><head></head><body></body></html>" : host);
});

const pageOf = (id, loadMs) => `<!doctype html><html data-rid="${id}"><body>page ${id}<script src="/slow?ms=${loadMs}&id=${id}"></script></body></html>`;

async function scenario(page, label, first, second, secondAfter) {
  await page.goto(`http://localhost:${server.address().port}/`);
  const html = { first: pageOf(1, first), second: pageOf(2, second) };
  await page.evaluate((value) => window.update({ options: { allowScripts: true }, title: "t", html: value }), html.first);
  await page.waitForTimeout(secondAfter);
  await page.evaluate((value) => window.update({ options: { allowScripts: true }, title: "t", html: value }), html.second);
  await page.waitForTimeout(3000);
  const frames = await page.evaluate(() => [...document.querySelectorAll("iframe")].map((frame) =>
    `${frame.id} rid=${frame.contentDocument.documentElement.getAttribute("data-rid")} ${frame.style.visibility}`));
  console.log(`${label}: load of page 1 ${first} ms, of page 2 ${second} ms, page 2 assigned after ${secondAfter} ms -> ${frames.join(" | ")}`);
}

server.listen(0, async () => {
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage();
    for (const [first, second, after] of [[700, 400, 500], [0, 400, 500], [150, 400, 100], [400, 400, 100], [700, 0, 500], [700, 400, 800], [700, 400, 300], [700, 100, 650]]) {
      await scenario(page, "case", first, second, after);
    }
  } finally {
    await browser.close();
    server.close();
  }
});
