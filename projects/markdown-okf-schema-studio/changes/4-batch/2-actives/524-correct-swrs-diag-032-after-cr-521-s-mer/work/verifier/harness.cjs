// CR-524 Verifier real-flow harness (head e9223d0). Run from a built worktree
// (npm run compile && npm run bundle):
//   node --import ./scripts/register-myst-patches.mjs <this file> <worktree> <output folder> <set> [themes]
// Flow per set: one Markdown document (and its .puml files) -> real renderPreviewDocument -> real
// buildPreviewWebviewHtml with the built bundles -> headless Chromium with a stand-in for the VS Code
// webview API; !include requests go to the real PlantUmlController; the built-in engine draws. Then the
// Export button is clicked, the real HtmlExportController writes the file, which is opened with
// JavaScript off. A second page without the PlantUML bundle gives the code points the page holds.
// The message class of a picture is read here, independently of the page's own check.
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [worktree, outDir, setName, themeList = "light,dark"] = process.argv.slice(2);
const requireWt = createRequire(path.join(worktree, "package.json"));
const built = (relative) => require(path.join(worktree, "out", relative));
const { chromium } = requireWt("playwright-core");
const { renderPreviewDocument } = built("src/core/render/renderPipeline");
const { buildPreviewWebviewHtml } = built("src/session/webview");
const { createNodeFileSystem } = built("src/node-services/nodeFileSystem");
const { HtmlExportController } = built("src/session/features/htmlExport");
const { HostRequestController } = built("src/session/features/hostRequests");
const { PlantUmlController, createPlantUmlState } = built("src/session/features/plantUml");
const { createMemoryLogger } = built("src/host-memory/memoryLogger");
const { fakeAssetResolver } = built("test/shared/fakeAssets");
const { THEMES } = built("test/visual/themes");

const sets = require(path.join(__dirname, "cases.cjs"));
const cases = sets[setName];
if (!cases) throw new Error("unknown set " + setName);

const scrub = (text) => {
  let out = String(text);
  for (const [dir, label] of [[path.resolve(outDir), "<out>"], [path.resolve(worktree), "<worktree>"], [os.homedir(), "<home>"]]) {
    for (const form of [dir, dir.replace(/\\/g, "/"), pathToFileURL(dir).href, dir.replace(/\\/g, "\\\\")]) {
      out = out.split(form).join(label);
    }
  }
  return out.split(os.userInfo().username).join("<user>");
};
const say = (line) => console.log(scrub(line));
const hex = (text) => Array.from(text, (c) => "U+" + c.codePointAt(0).toString(16).toUpperCase().padStart(4, "0"));

const root = path.resolve(outDir, setName);
const workspace = path.join(root, "workspace");
fs.rmSync(root, { recursive: true, force: true });
fs.mkdirSync(workspace, { recursive: true });
const documentPath = path.join(workspace, "cases.md");

// Markdown of one case: a heading with its id, then the block in the asked form.
const markdown = [];
const files = {};
const addFile = (name, text) => {
  if (name in files && files[name] !== text) throw new Error("two contents for " + name);
  files[name] = text;
};
cases.forEach((c, i) => {
  c.id = "c" + String(i + 1).padStart(3, "0");
  markdown.push("## " + c.id, "");
  for (const [name, text] of Object.entries(c.files ?? {})) addFile(name, text);
  const form = c.form ?? "plantuml";
  if (form === "plantuml") markdown.push("```plantuml", ...c.lines, "```", "");
  else if (form === "{uml}" || form === "{plantuml}") markdown.push("```" + form, ...c.lines, "```", "");
  else if (form === "puml:{uml}" || form === "puml:{plantuml}") {
    const name = c.id + ".puml";
    addFile(name, c.lines.join(c.eol ?? "\n") + (c.eol ?? "\n"));
    markdown.push("```" + form.slice(5) + " " + name, "```", "");
  } else throw new Error("unknown form " + form);
});
const MARKDOWN = [...markdown, "The text after the figures.", ""].join("\n");
fs.writeFileSync(documentPath, MARKDOWN);
for (const [name, text] of Object.entries(files)) {
  fs.mkdirSync(path.dirname(path.join(workspace, name)), { recursive: true });
  fs.writeFileSync(path.join(workspace, name), text);
}

const nulCounts = (html) => ({ rawNul: html.split("\u0000").length - 1, nulEntity: (html.match(/&#x0*;|&#0+;/giu) || []).length });

async function buildPage(name, withBundles) {
  const fsys = createNodeFileSystem();
  const rendered = await renderPreviewDocument({
    files: fsys, document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => MARKDOWN },
    workspaceRoot: workspace, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin",
  });
  const bundle = fakeAssetResolver({ cspSource: "file:", url: (p) => pathToFileURL(p).href, extensionRoot: worktree });
  const assets = withBundles ? bundle : { ...bundle, bundleUri: (...s) => /Preview\.js$/u.test(s[0]) ? undefined : bundle.bundleUri(...s) };
  const context = {
    activeSourceFile: documentPath, documentId: pathToFileURL(documentPath).toString(), revision: 1, requestId: 1,
    previewThemeMode: "current",
    initialViewPreferences: { zoom: 100, widthMode: "auto", toc: false, incomingChanges: true, comments: true, toolbarCollapsed: false },
  };
  const result = await buildPreviewWebviewHtml(fsys, rendered.html, workspace, assets, context, workspace,
    undefined, undefined, true, [], "builtin");
  const pagePath = path.join(root, name + ".page.html");
  // VS Code hands the webview a string; from a file Chromium must not guess the encoding, so the
  // page is written with a byte order mark (the HTML itself is unchanged).
  fs.writeFileSync(pagePath, "﻿" + result.html);
  return { pagePath, nul: { rendered: nulCounts(rendered.html), page: nulCounts(result.html) } };
}

async function openPage(browser, pagePath, themeId) {
  const page = await browser.newPage({ viewport: { width: 900, height: 1000 }, deviceScaleFactor: 1 });
  const problems = [];
  page.on("pageerror", (error) => problems.push(error.message));
  await page.addInitScript(() => {
    window.__posted = [];
    window.acquireVsCodeApi = () => ({ getState: () => ({}), setState: () => undefined, postMessage: (m) => { window.__posted.push(m); } });
  });
  await page.goto(pathToFileURL(pagePath).href);
  const charset = await page.evaluate(() => document.characterSet);
  if (charset !== "UTF-8") throw new Error("page decoded as " + charset);
  const theme = THEMES.find((t) => t.id === themeId);
  await page.evaluate(({ variables, id }) => {
    document.body.classList.add(id === "dark" ? "vscode-dark" : "vscode-light");
    for (const [name, value] of Object.entries(variables)) document.body.style.setProperty(name, value);
  }, { variables: theme.variables, id: themeId });
  return { page, problems };
}

async function connectIncludes(page, asked) {
  const fsys = createNodeFileSystem();
  const manager = {
    host: { files: fsys, logger: createMemoryLogger(), capabilities: { processes: true }, workspace: { trusted: true, folders: () => [{ path: workspace }] } },
    activePathOf: () => documentPath, canonicalPath: (p) => p,
  };
  manager.requests = new HostRequestController(manager);
  const controller = new PlantUmlController(manager);
  const handlers = new Map();
  controller.register({ on: (type, handler) => handlers.set(type, handler) });
  const preview = {
    plantUmlEngineSettings: { useJar: false }, workspaceRoot: workspace, restrictedReads: false, plantUml: createPlantUmlState(),
    postToPage: async (m) => { await page.evaluate((data) => window.dispatchEvent(new MessageEvent("message", { data })), m); return true; },
  };
  await page.exposeFunction("__toHost", async (message) => {
    asked.push(message.path);
    preview.documentUri = message.documentId;
    await handlers.get("previewPlantUmlInclude")(message, preview);
  });
  await page.evaluate(() => {
    const forward = (m) => { if (m.type === "previewPlantUmlInclude") window.__toHost(m); };
    const push = window.__posted.push.bind(window.__posted);
    window.__posted.forEach(forward);
    window.__posted.push = (m) => { forward(m); return push(m); };
  });
}

// One row per figure, tied to its case by the heading before it.
const read = (page) => page.evaluate(() => {
  const out = [];
  let heading = "";
  for (const el of document.querySelectorAll("h2, .myst-plantuml-diagram, .myst-plantuml-file-error")) {
    if (el.tagName === "H2") { heading = (el.textContent.match(/c\d{3}/u) || [""])[0]; continue; }
    const s = el.parentElement.querySelector(":scope > details.myst-plantuml-source");
    const src = el.querySelector("img")?.getAttribute("src") || "";
    const svg = src ? decodeURIComponent(src.slice(src.indexOf(",") + 1)) : "";
    const texts = svg ? [...new DOMParser().parseFromString(svg, "image/svg+xml").querySelectorAll("text")].map((e) => e.textContent) : [];
    out.push({
      id: heading, state: el.getAttribute("data-render-state") || "pending", dark: el.getAttribute("data-plantuml-dark"), picture: Boolean(src),
      display: s ? getComputedStyle(s).display : "NO-DETAILS", open: s ? s.open : null,
      box: s ? Math.round(s.querySelector("summary").getBoundingClientRect().height) : 0,
      says: texts.join(" ").replace(/\s+/gu, " "), compact: texts.join("").replace(/\s+/gu, ""),
      message: el.querySelector("p")?.textContent ?? "", src,
    });
  }
  return out;
});

const classify = (row) => {
  if (!row.picture) return row.message ? "page-message" : "nothing";
  const found = [];
  if (/\[From[^[\]]*\(line\d+\)\]/u.test(row.compact)) found.push("banner");
  if (row.compact.includes("DiagramnotsupportedbythisreleaseofPlantUML")) found.push("unsupported");
  if (row.compact.includes("YourdatadoesnotsoundlikeJSONdata")) found.push("json");
  if (row.compact.includes("YourdatadoesnotsoundlikeYAMLdata")) found.push("yaml");
  if (row.compact.includes("Syntaxerror!")) found.push("ebnf");
  return found.join("+") || "none";
};

async function exportFile(page, name) {
  await page.evaluate(() => { window.__posted.length = 0; });
  await page.locator("[data-sphinx-preview-export]").first().evaluate((button) => button.click());
  await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewExportHtml"), undefined, { timeout: 60_000 });
  const message = await page.evaluate(() => window.__posted.find((m) => m.type === "previewExportHtml"));
  const target = path.join(root, name + ".export.html");
  const answers = [];
  const manager = {
    host: {
      files: createNodeFileSystem(), logger: createMemoryLogger(), workspace: { folders: () => [{ path: workspace }] },
      ui: { confirm: async () => true, pickSaveFile: async () => target, showInformation: async () => undefined, showError: async (m) => { throw new Error(m); } },
    },
    activePathOf: () => documentPath,
  };
  manager.requests = new HostRequestController(manager);
  const controller = new HtmlExportController(manager);
  const handlers = new Map();
  controller.register({ on: (type, handler) => handlers.set(type, handler) });
  await handlers.get("previewExportHtml")(message, {
    documentUri: message.documentId, document: { id: message.documentId, path: documentPath }, configuration: { maxContentWidth: 900 },
    panel: { bundleRoot: path.join(worktree, "out", "bundle") }, webview: { html: "", nonce: "", resources: new Map() },
    postToPage: async (m) => { answers.push(m); return true; },
  });
  return { target, ok: answers.find((m) => m.type === "previewExportHtmlResult")?.ok };
}

(async () => {
  const browser = await chromium.launch({ args: ["--allow-file-access-from-files"] });
  const noJs = await browser.newContext({ javaScriptEnabled: false, viewport: { width: 900, height: 1000 } });
  const report = {};
  let bad = 0;
  try {
    // The code points the page holds, before any script reads the block.
    const bare = await buildPage("pending", false);
    const pending = await openPage(browser, bare.pagePath, "light");
    await pending.page.waitForTimeout(1000);
    const held = await pending.page.evaluate(() => {
      const out = {};
      let heading = "";
      for (const el of document.querySelectorAll("h2, .myst-plantuml-diagram")) {
        if (el.tagName === "H2") heading = (el.textContent.match(/c\d{3}/u) || [""])[0];
        else out[heading] = { raw: el.textContent, state: el.getAttribute("data-render-state"), file: el.hasAttribute("data-plantuml-file") };
      }
      return out;
    });
    await pending.page.close();
    say(`== ${setName}: cases=${cases.length} figures held=${Object.keys(held).length} NUL in rendered html=${JSON.stringify(bare.nul.rendered)} in page html=${JSON.stringify(bare.nul.page)}`);

    for (const themeId of themeList.split(",")) {
      const { pagePath } = await buildPage(themeId, true);
      const { page, problems } = await openPage(browser, pagePath, themeId);
      const asked = [];
      await connectIncludes(page, asked);
      let waited = "all settled";
      await page.waitForFunction(({ n, dark }) => {
        const all = [...document.querySelectorAll(".myst-plantuml-diagram")];
        return all.length === n && all.every((d) => d.hasAttribute("data-render-state") && d.getAttribute("data-plantuml-dark") === dark);
      }, { n: cases.length, dark: String(themeId === "dark") }, { timeout: 480_000, polling: 500 })
        .catch((e) => { waited = "WAIT FAILED: " + e.message.split("\n")[0]; });
      await page.waitForTimeout(3000);
      const preview = await read(page);
      const exported = await exportFile(page, themeId);
      const scripts = (fs.readFileSync(exported.target, "utf8").match(/<script/giu) || []).length;
      const reader = await noJs.newPage();
      await reader.goto(pathToFileURL(exported.target).href);
      if (await reader.evaluate(() => document.characterSet) !== "UTF-8") throw new Error("export not decoded as UTF-8");
      const outRows = await read(reader);
      await reader.close();
      say(`== ${setName} ${themeId}: ${waited}; preview figures ${preview.length}/${cases.length}, export figures ${outRows.length}, export ok=${exported.ok} scripts=${scripts}, includes asked=${asked.length}, pageErrors=${JSON.stringify(problems)}`);
      if (waited !== "all settled" || problems.length || !exported.ok) bad += 1;
      report[themeId] = cases.map((c) => {
        const p = preview.find((r) => r.id === c.id) ?? {};
        const e = outRows.find((r) => r.id === c.id) ?? {};
        const raw = held[c.id]?.raw;
        const at = raw === undefined ? -1 : raw.search(/start/iu);
        const head = raw === undefined ? "" : raw.slice(0, at < 0 ? 24 : at);
        const trimmed = raw === undefined ? "" : raw.trim();
        const trimmedAt = trimmed.search(/start/iu);
        const trimmedHead = trimmed.slice(0, trimmedAt < 0 ? 24 : trimmedAt);
        const lost = (c.must ?? []).filter((cp) => !head.includes(String.fromCodePoint(cp)));
        const present = (c.absent ?? []).filter((cp) => (raw ?? "").includes(String.fromCodePoint(cp)));
        const msg = p.state ? classify(p) : "missing";
        const shown = p.state === "error" || p.state === "unavailable";
        const surface = (r) => r.display === (shown ? "block" : "none") && r.open === false && (shown ? r.box > 0 : true);
        const consistent = surface(p) && surface(e) && p.state === e.state && p.src === e.src && p.dark === String(themeId === "dark");
        const want = c.expect ?? {};
        const saysOk = want.says === undefined || (p.says ?? "").includes(want.says);
        const ok = consistent && lost.length === 0 && present.length === 0 && saysOk
          && (want.state === undefined || p.state === want.state) && (want.msg === undefined || msg === want.msg);
        const info = want.state === undefined && want.msg === undefined;
        if (!ok) bad += 1;
        const show = hex(head).length > 18 ? [...hex(head).slice(0, 8), "...", ...hex(head).slice(-8)] : hex(head);
        say([ok ? (info ? "info" : "ok  ") : "BAD ", c.id, p.state, "msg=" + msg, "prev=" + p.display, "exp=" + e.display, "open=" + p.open + "/" + e.open,
          consistent ? "" : "INCONSISTENT", lost.length ? "LOST " + lost.join(",") : "", present.length ? "PRESENT " + present.join(",") : "",
          "|", c.name, "| held[" + show.join(" ") + "]",
          hex(trimmedHead).join(" ") === hex(head).join(" ") ? "" : "trim[" + hex(trimmedHead).slice(-8).join(" ") + "]",
          c.img ? "img=" + (p.src ? require("node:crypto").createHash("sha256").update(p.src).digest("hex").slice(0, 12) + " chars=" + p.src.length : "none") : "",
          c.show ? "| says: " + (p.says || p.message || "").slice(0, 150) : (ok ? "" : "| says: " + (p.says || p.message || "").slice(0, 150))].filter(Boolean).join(" "));
        return { id: c.id, name: c.name, form: c.form ?? "plantuml", want, ok, state: p.state, msg, preview: p.display, export: e.display, held: hex(head), trimmed: hex(trimmedHead), says: scrub((p.says || p.message || "").slice(0, 300)) };
      });
      await page.close();
    }
  } finally {
    await browser.close();
    fs.writeFileSync(path.join(root, "report.json"), JSON.stringify(report, null, 1));
  }
  say(`== ${setName}: cases=${cases.length} themes=${themeList} mismatches=${bad}`);
})().catch((error) => { console.error(scrub(error.stack ?? error)); process.exit(1); });
