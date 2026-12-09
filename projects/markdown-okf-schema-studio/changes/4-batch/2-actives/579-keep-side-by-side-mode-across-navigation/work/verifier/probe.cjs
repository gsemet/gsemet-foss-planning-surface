// Real-flow probe of CR-579: the compiled extension (StudioActivation) of one checkout against the
// repo's fake vscode module and a real Git repository, its page in a real Chromium, with the page's
// messages carried both ways. The same script runs on the base and on the head checkout.
//
// Usage (after `npm run compile` and `npm run bundle` in <root>):
//   node probe.cjs <root of the checkout> <evidence folder> <label: before|after> <theme: light|dark>
"use strict";
const path = require("node:path");
const fs = require("node:fs");
const { execFileSync } = require("node:child_process");

const [root, outDir, label, theme] = process.argv.slice(2);
const h = require(path.join(root, "out/test/host/lifeReqHarness.js"));
const { THEMES } = require(path.join(root, "out/test/visual/themes.js"));
const { chromium } = require(path.join(root, "node_modules/playwright-core"));

const ORIGIN = "http://studio.test";
const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));
const repo = h.workspaceRoot;
const git = (...args) => execFileSync("git", ["-C", repo, ...args], { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"] });

// Two committed documents with uncommitted edits, and one document Git does not track.
const A = ["# First document", "", "Alpha paragraph, committed text.", "",
  "[Second document](b.md) and [Untracked document](untracked.md).", ""];
const B = ["# Second document", "", "Beta paragraph, committed text.", "", "[First document](a.md).", ""];
fs.writeFileSync(path.join(repo, "a.md"), A.join("\n"));
fs.writeFileSync(path.join(repo, "b.md"), B.join("\n"));
git("init", "-q");
git("config", "user.name", "Probe");
git("config", "user.email", "probe@example.invalid");
git("config", "core.autocrlf", "false");
git("add", "a.md", "b.md");
git("commit", "-q", "-m", "baseline");
const commit = git("rev-parse", "HEAD").trim();
fs.writeFileSync(path.join(repo, "a.md"), A.join("\n").replace("Alpha paragraph, committed text.", "Alpha paragraph, edited since the last commit."));
fs.writeFileSync(path.join(repo, "b.md"), B.join("\n").replace("Beta paragraph, committed text.", "Beta paragraph, edited since the last commit."));
fs.writeFileSync(path.join(repo, "untracked.md"), "# Untracked document\n\nThis file was never committed.\n\n[First document](a.md).\n");

const repository = {
  state: { HEAD: { commit }, onDidChange: () => ({ dispose() {} }) },
  show: async (_ref, file) => git("show", `HEAD:${path.relative(repo, file).split(path.sep).join("/")}`),
};
h.fake.vscode.extensions.getExtension = (id) => (id === "vscode.git"
  ? { isActive: true, activate: async () => undefined, exports: { getAPI: () => ({ getRepository: () => repository }) } }
  : undefined);

// The fake knows no built-in command and fires no editor event: give it VS Code's "vscode.open" (a
// followed link and Back/Next open the target with it) and the active editor event that follows.
const showTextDocument = h.fake.vscode.window.showTextDocument;
h.fake.vscode.window.showTextDocument = async (...args) => {
  const editor = await showTextDocument(...args);
  setTimeout(() => h.fake.controls.events.changeActiveEditor.fire(editor), 0);
  return editor;
};

h.fake.vscode.commands.registerCommand("vscode.open", async (uri) => {
  await h.fake.vscode.window.showTextDocument(await h.fake.vscode.workspace.openTextDocument(uri));
});

// One queue keeps the order of the documents assigned to the webview and of the messages posted to it.
const queue = [];
const createPanel = h.fake.vscode.window.createWebviewPanel;
h.fake.vscode.window.createWebviewPanel = (...args) => {
  const panel = createPanel(...args);
  panel.webview.cspSource = ORIGIN;
  panel.webview.asWebviewUri = (uri) => {
    const url = `${ORIGIN}/f/${uri.fsPath.split(path.sep).map(encodeURIComponent).join("/")}`;
    return { toString: () => url, fsPath: uri.fsPath, path: new URL(url).pathname, scheme: "http" };
  };
  const post = panel.webview.postMessage;
  panel.webview.postMessage = (message) => { queue.push({ message }); return post(message); };
  panel.htmlAssignments.push = function push(html) {
    queue.push({ html });
    return Array.prototype.push.call(this, html);
  };
  return panel;
};

const TYPES = { ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".woff2": "font/woff2", ".svg": "image/svg+xml" };

async function main() {
  const timers = { enable() {}, tick() {}, reset() {} };
  const studio = h.startStudio(timers);
  // Real timers drive this run, so the render clock the harness froze goes back to the wall clock.
  require(path.join(root, "out/test/host/renderClock.js")).releaseRenderClock();
  const { panel } = await studio.openSide(path.join(repo, "a.md")).catch((error) => {
    for (const created of h.fake.controls.panels) console.error(JSON.stringify(created.htmlAssignments.map((html) => html.slice(-1500))), JSON.stringify(created.posted).slice(0, 2000));
    throw error;
  });

  const browser = await chromium.launch();
  const context = await browser.newContext({ viewport: { width: 1100, height: 620 }, deviceScaleFactor: 1 });
  const page = await context.newPage();
  const pageErrors = [];
  page.on("pageerror", (error) => pageErrors.push(String(error)));
  let currentHtml = "";
  let loads = 0;
  await context.route(`${ORIGIN}/**`, (route) => {
    const url = new URL(route.request().url());
    if (url.pathname === "/page") return route.fulfill({ contentType: "text/html; charset=utf-8", body: currentHtml });
    if (url.pathname.startsWith("/f/")) {
      const file = url.pathname.slice(3).split("/").map(decodeURIComponent).join(path.sep);
      if (fs.existsSync(file)) return route.fulfill({ contentType: TYPES[path.extname(file)] ?? "application/octet-stream", body: fs.readFileSync(file) });
    }
    return route.fulfill({ status: 404, body: "" });
  });
  const sent = [];
  await page.exposeFunction("__toHost", (message) => { sent.push(message.type); panel.fromPage.fire(message); });
  const palette = THEMES.find((candidate) => candidate.id === theme);
  await page.addInitScript(({ variables, kind }) => {
    window.acquireVsCodeApi = () => ({
      postMessage: (message) => window.__toHost(message),
      getState: () => JSON.parse(sessionStorage.getItem("state") ?? "null") ?? undefined,
      setState: (state) => { sessionStorage.setItem("state", JSON.stringify(state)); return state; },
    });
    document.addEventListener("DOMContentLoaded", () => {
      document.body.classList.add(kind);
      for (const [name, value] of Object.entries(variables)) document.body.style.setProperty(name, value);
    });
  }, { variables: palette.variables, kind: `vscode-${theme}` });

  const fromHost = [];
  let pumping = true;
  let lastEvent = Date.now();
  const pump = (async () => {
    while (pumping) {
      const next = queue.shift();
      if (!next) { await sleep(20); continue; }
      lastEvent = Date.now();
      if (next.html !== undefined) {
        currentHtml = next.html;
        loads += 1;
        await page.goto(`${ORIGIN}/page?load=${loads}`, { waitUntil: "load" });
      } else {
        fromHost.push(next.message.type);
        await page.evaluate((message) => window.postMessage(message, "*"), next.message);
      }
    }
  })();
  const settle = async () => {
    lastEvent = Date.now();
    while (queue.length > 0 || Date.now() - lastEvent < 2500) await sleep(100);
  };

  const state = () => page.evaluate(() => ({
    title: document.querySelector("#sphinx-myst-preview-content h1")?.textContent?.replace(/¶|#$/gu, "").trim(),
    pressed: document.querySelector("[data-sphinx-preview-sbs-toggle]")?.getAttribute("aria-pressed"),
    mode: document.documentElement.getAttribute("data-sphinx-preview-sbs"),
    cards: [...document.querySelectorAll("[data-okf-sbs-card]")].filter((card) => card.getClientRects().length > 0)
      .map((card) => card.textContent.replace(/\s+/gu, " ").trim().slice(0, 120)),
    unavailable: [...document.querySelectorAll("[data-okf-sbs-unavailable]")].filter((node) => node.getClientRects().length > 0)
      .map((node) => `${node.getAttribute("role")}: ${node.textContent.trim()}`),
  }));
  const step = async (name, action, shot) => {
    await action();
    await settle();
    console.log(`${label} ${theme} ${name}: ${JSON.stringify(await state())} posted by the page: ${[...new Set(sent.splice(0))].join(",") || "nothing"} | by the host: ${[...new Set(fromHost.splice(0))].join(",")}`);
    if (shot) await page.mouse.move(5, 600);
    if (shot) await page.screenshot({ path: path.join(outDir, `${shot}-${theme}-${label}.png`) });
  };
  const link = (text) => () => page.locator("#sphinx-myst-preview-content a", { hasText: text }).first().click();
  const back = () => page.locator("[data-sphinx-preview-back]").click();
  const next = () => page.locator("[data-sphinx-preview-next]").click();
  // The Side-by-side button sits on the second toolbar row, shown with the view controls button.
  const toggle = async () => {
    const button = page.locator("[data-sphinx-preview-sbs-toggle]");
    if (!(await button.isVisible())) await page.locator("[data-sphinx-preview-toolbar-collapse]").click();
    await button.click();
  };

  await step("1 open a.md", async () => {});
  // The preview starts on its own Cream theme; the dark run picks the VS Code theme ("current"), so
  // that the new message is also seen over dark theme colours.
  if (theme === "dark") {
    await step("1b preview theme to current", async () => {
      const button = page.locator("[data-sphinx-preview-theme-toggle]");
      if (!(await button.isVisible())) await page.locator("[data-sphinx-preview-toolbar-collapse]").click();
      for (let clicks = 0; clicks < 6 && (await button.getAttribute("data-theme-mode")) !== "current"; clicks += 1) await button.click();
    });
  }
  await step("2 side-by-side on", toggle, "1-first-on");
  await step("3 link to b.md", link("Second document"), "2-second-after-link");
  await step("4 Back", back, "3-first-after-back");
  await step("5 Next", next, "4-second-after-next");
  await step("6 Back", back);
  await step("7 link to untracked.md", link("Untracked document"), "5-untracked");
  await step("8 Back from untracked", back, "6-first-back-from-untracked");
  await step("9 side-by-side off", toggle);
  await step("10 link to b.md, off", link("Second document"), "7-second-off");
  await step("11 Back, off", back);
  await step("12 Next, off", next);

  console.log(`${label} ${theme} page loads: ${loads}; page errors: ${JSON.stringify(pageErrors)}`);
  pumping = false;
  await pump;
  await browser.close();
  studio.close();
}

main().then(() => process.exit(0), (error) => {
  console.error(error);
  process.exit(1);
});
