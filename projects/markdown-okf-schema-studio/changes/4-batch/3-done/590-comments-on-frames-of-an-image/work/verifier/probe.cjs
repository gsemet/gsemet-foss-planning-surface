/* Verifier probe for CR-590: the real renderer, page runtime and comments controller in Chromium.
 * Run: node --import <tree>/scripts/register-myst-patches.mjs probe.cjs <tree> <head worktree> <mode> <pages dir> <shots dir>
 * <tree> is the head worktree or the detached base; images and fixture text are read from the head worktree. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL, fileURLToPath } = require("node:url");

const [tree, head, mode, pagesDir, shotsDir] = process.argv.slice(2);
const from = (p) => require(path.join(tree, "out", p));
const { chromium } = require(path.join(head, "node_modules", "playwright-core"));
const { renderPreviewDocument } = from("src/core/render/renderPipeline");
const { createNodeFileSystem } = from("src/node-services/nodeFileSystem");
const { buildPreviewWebviewHtml } = from("src/session/webview");
const { fakeAssetResolver } = from("test/shared/fakeAssets");
const { pageRuntimeScript } = from("test/page/runtimeHarness");
const { THEMES } = from("test/visual/themes");
const { setup, postNow } = from("test/session/commentHarness");
const label = path.resolve(tree) === path.resolve(head) ? "after" : "before";

async function buildPage(name, markdown, extraFiles = {}) {
  const root = path.join(path.resolve(pagesDir), `${label}-${name}`);
  fs.rmSync(root, { recursive: true, force: true });
  const docs = path.join(root, "fixtures");
  fs.mkdirSync(docs, { recursive: true });
  fs.cpSync(path.join(head, "test", "visual", "external-img"), path.join(root, "external-img"), { recursive: true });
  for (const [file, data] of Object.entries(extraFiles)) {
    fs.mkdirSync(path.dirname(path.join(docs, file)), { recursive: true });
    fs.writeFileSync(path.join(docs, file), data);
  }
  fs.mkdirSync(path.join(root, "out", "bundle"), { recursive: true });
  fs.writeFileSync(path.join(root, "out", "bundle", "preview.js"), pageRuntimeScript());
  const documentPath = path.join(fs.realpathSync(docs), "doc.md");
  fs.writeFileSync(documentPath, markdown);
  const rendered = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => markdown },
    workspaceRoot: root,
    requestId: 1,
    isWorkspaceTrusted: () => true,
  });
  const assets = fakeAssetResolver({ cspSource: "file:", url: (p) => pathToFileURL(p).href, extensionRoot: root });
  const bundle = { ...assets, bundleUri: (...s) => (s[0] === "preview.js" ? assets.bundleUri(...s) : undefined) };
  const built = await buildPreviewWebviewHtml(createNodeFileSystem(), rendered.html, docs, bundle, {
    activeSourceFile: documentPath, documentId: pathToFileURL(documentPath).toString(), revision: 1, requestId: 1,
    previewThemeMode: "current", commentsEnabled: true,
  }, root, undefined, 800, true, [], "builtin");
  const pagePath = path.join(root, "page.html");
  fs.writeFileSync(pagePath, built.html);
  return { pagePath, documentPath, resources: built.resources, markdown };
}

async function open(browser, built, themeId, viewport = { width: 1000, height: 900 }, duringHint = false) {
  const page = await browser.newPage({ viewport });
  const problems = [];
  page.on("pageerror", (e) => problems.push(String(e)));
  page.on("console", (m) => { if (m.type() === "error") problems.push(m.text()); });
  await page.addInitScript(() => {
    window.__posted = [];
    window.__drags = [];
    document.addEventListener("dragstart", (e) => window.__drags.push(e), true);
    window.acquireVsCodeApi = () => ({ getState: () => ({}), setState: () => undefined, postMessage: (m) => window.__posted.push(m) });
  });
  await page.goto(pathToFileURL(built.pagePath).href);
  await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewReady"));
  const theme = THEMES.find((t) => t.id === themeId);
  await page.evaluate(({ variables, dark }) => {
    for (const [n, v] of Object.entries(variables)) document.body.style.setProperty(n, v);
    document.body.classList.add(dark ? "vscode-dark" : "vscode-light");
    document.documentElement.setAttribute("data-sphinx-preview-theme", dark ? "2" : "1");
  }, { variables: theme.variables, dark: themeId === "dark" });
  if (duringHint) await page.waitForFunction(() => document.querySelector("[data-sphinx-preview-toolbar-hint]") && !document.querySelector("[data-sphinx-preview-toolbar-animating]"));
  else await page.waitForFunction(() => !document.querySelector("[data-sphinx-preview-toolbar-hint], [data-sphinx-preview-toolbar-animating]"));
  await page.evaluate(() => Promise.all([...document.images].map((i) => i.decode().catch(() => undefined))));
  page.problems = problems;
  await settle(page);
  return page;
}

const settle = (page) => page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));

async function zoomTo(page, percent) {
  for (;;) {
    const current = await page.evaluate(() => Number(document.documentElement.getAttribute("data-sphinx-preview-zoom") || 100));
    if (current === percent) return;
    await page.$eval(current < percent ? "[data-sphinx-preview-zoom-in]" : "[data-sphinx-preview-zoom-out]", (e) => e.click());
    await settle(page);
  }
}

/** The real comments controller over the in-memory store, on the built document. */
function session(built, text = built.markdown) {
  const s = setup();
  const id = `file://${built.documentPath}`;
  s.files.set(built.documentPath, text);
  const document = s.store.add(id, text, built.documentPath);
  const preview = s.preview({
    documentUri: id,
    webview: { resources: built.resources },
    stage: { activeDocumentPath: built.documentPath, activeDocumentIdentity: id, activeDocumentRevision: 2, requestId: 5 },
  });
  return { s, document, preview };
}

async function deliver(page, message) {
  await page.evaluate((m) => {
    const ready = window.__posted.find((p) => p.type === "previewReady");
    window.dispatchEvent(new MessageEvent("message", { data: { ...m, documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId } }));
  }, message);
  await settle(page);
}

async function postThreads(built, page, text) {
  const { s, preview } = session(built, text);
  await postNow(s, preview);
  const message = s.posted.filter((m) => m.type === "previewComments").at(-1);
  await deliver(page, message);
  await settle(page);
  return message.threads;
}

const marks = (page) => page.evaluate(() => {
  const style = (e) => { const c = getComputedStyle(e); return `${c.outlineStyle} ${c.outlineWidth} / border ${c.borderTopStyle} ${c.borderTopWidth}`; };
  return {
    frames: [...document.querySelectorAll("[data-okf-comment-frame]")].map((e) => `${e.getAttribute("data-okf-comment-thread")} ${style(e)}`),
    outlines: [...document.querySelectorAll("[data-okf-comment-outline]")].map((e) => `${e.getAttribute("data-okf-comment-thread")} ${style(e)}`),
    imgThread: [...document.querySelectorAll("img[data-okf-comment-thread]")].map((e) => `${e.getAttribute("data-okf-comment-thread")} ${e.alt} ${style(e)}`),
    orphanBox: [...document.querySelectorAll("[data-okf-orphan-comments], [data-sphinx-preview-orphan-comments], [data-okf-comment-orphans]")].map((e) => e.textContent.slice(0, 200)),
  };
});

/** Saved threads of the shipped fixture 45 (its picture section), at 70 % and 200 %, light and dark. */
async function saved(browser) {
  const fixture = fs.readFileSync(path.join(head, "test", "visual", "fixtures", "45-review-threads.md"), "utf8").replace(/\r\n/g, "\n");
  const section = fixture.slice(fixture.indexOf("## Written on a picture"));
  if (!section.startsWith("## ")) throw new Error("section not found");
  const built = await buildPage("saved", section);
  for (const theme of ["light", "dark"]) {
    for (const zoom of [70, 200]) {
      const page = await open(browser, built, theme, { width: 1000, height: zoom === 200 ? 1100 : 900 });
      await zoomTo(page, zoom);
      const threads = await postThreads(built, page);
      await settle(page);
      console.log(label, theme, zoom, "threads:", JSON.stringify(threads.map((t) => ({
        id: t.id, orphaned: t.orphaned, reason: t.reason ?? t.orphanReason, resolved: t.resolved, kind: t.target?.kind, notFound: t.targetNotFound,
      }))));
      console.log(label, theme, zoom, "marks:", JSON.stringify(await marks(page)));
      await page.mouse.move(0, 0);
      await page.screenshot({ path: path.join(shotsDir, `${label}-saved-${zoom}-${theme}.png`), fullPage: true });
      const toolbar = page.locator('img[alt="Toolbar"]');
      await toolbar.scrollIntoViewIfNeeded();
      await settle(page);
      const box = await toolbar.boundingBox();
      await page.mouse.click(box.x + box.width / 2, box.y + box.height / 2);
      await settle(page);
      const popover = await page.evaluate(() => [...document.querySelectorAll("[data-okf-comment-popover], [role=dialog]")].map((e) => e.innerText));
      console.log(label, theme, zoom, "popover on the Toolbar picture:", JSON.stringify(popover));
      if (popover.length) await page.screenshot({ path: path.join(shotsDir, `${label}-notfound-popover-${zoom}-${theme}.png`) });
      console.log(label, theme, zoom, "problems:", JSON.stringify(page.problems));
      await page.close();
    }
  }
}

/** A made-up settings screen, drawn by Chromium. */
async function settingsPicture(browser) {
  const page = await browser.newPage({ viewport: { width: 640, height: 360 } });
  await page.setContent(`<body style="margin:0;font:15px sans-serif;background:#eef1f5;width:640px;height:360px;position:relative">
    <div style="background:#2f4a6b;color:#fff;padding:14px 18px;font-size:18px">Settings</div>
    <div style="position:absolute;right:20px;top:10px;background:#fff;color:#2f4a6b;border-radius:5px;padding:6px 16px">Save</div>
    <div style="position:absolute;left:24px;top:84px">Project name</div>
    <div style="position:absolute;left:24px;top:108px;width:340px;height:30px;background:#fff;border:1px solid #9aa7b8"></div>
    <div style="position:absolute;left:24px;top:164px">Notify me by e-mail</div>
    <div style="position:absolute;left:340px;top:162px;width:22px;height:22px;background:#fff;border:1px solid #9aa7b8"></div>
    <div style="position:absolute;left:24px;bottom:24px;background:#b04040;color:#fff;border-radius:5px;padding:8px 18px">Delete project</div>
    <div style="position:absolute;right:20px;bottom:30px;background:#dde3ea;border-radius:5px;padding:8px 18px">Cancel</div></body>`);
  const data = await page.screenshot();
  await page.close();
  return data;
}

const SOURCE = "# Settings\n\nClick ![The settings page](images/settings.png) to open it.\n\nThe form saves on its own.\n";

async function drag(page, selector, a, b, shotWhileDown) {
  const picture = page.locator(selector);
  await picture.evaluate((e) => e.scrollIntoView({ block: "center" }));
  await settle(page);
  const r = await picture.boundingBox();
  await page.mouse.move(r.x + r.width * a[0], r.y + r.height * a[1]);
  await page.mouse.down();
  await page.mouse.move(r.x + r.width * b[0], r.y + r.height * b[1], { steps: 6 });
  await settle(page);
  if (shotWhileDown) await page.screenshot({ path: shotWhileDown });
  await page.mouse.up();
  await settle(page);
}

const composeState = (page) => page.evaluate(() => ({
  box: !!document.querySelector("[data-okf-comment-compose]"),
  quote: document.querySelector("[data-okf-comment-quote]")?.textContent,
  drafts: document.querySelectorAll("[data-okf-comment-draft]").length,
  removes: document.querySelectorAll("[data-okf-draft-remove]").length,
  saveDisabled: document.querySelector("[data-okf-comment-compose-save]")?.disabled,
  nativeImageDrags: window.__drags.filter((e) => !e.defaultPrevented).length,
  dragStarts: window.__drags.length,
}));

/** Two frames drawn, then a real create by the controller; the written file and its re-display. */
async function draw(browser) {
  const picture = await settingsPicture(browser);
  const built = await buildPage("draw", SOURCE, { "images/settings.png": picture });
  for (const theme of ["light", "dark"]) {
    const page = await open(browser, built, theme, { width: 900, height: 700 });
    const img = 'img[alt="The settings page"]';
    await drag(page, img, [0.82, 0.03], [0.98, 0.15], label === "before" ? path.join(shotsDir, `before-drag-held-${theme}.png`) : undefined);
    console.log(label, theme, "after drag 1:", JSON.stringify(await composeState(page)));
    await drag(page, img, [0.02, 0.82], [0.3, 0.96]);
    console.log(label, theme, "after drag 2:", JSON.stringify(await composeState(page)));
    if (label === "after") await page.fill("[data-okf-comment-compose-input]", "These two buttons should be aligned.");
    await page.screenshot({ path: path.join(shotsDir, `${label}-drawing-${theme}.png`) });
    if (label === "after" && theme === "light") {
      await page.click("[data-okf-comment-compose-save]");
      const message = await page.evaluate(() => window.__posted.filter((m) => m.type === "previewCommentCreate").at(-1));
      console.log("create message:", JSON.stringify({ ...message, documentId: "<doc>", target: { ...message.target, src: `<page uri>/${message.target.src.split("/").slice(-2).join("/")}` } }));
      const { s, document, preview } = session(built);
      await s.send("previewCommentCreate", { ...message, revision: document.revision }, preview);
      console.log("create results:", JSON.stringify(s.posted.filter((m) => m.type === "previewCommentResult").map((m) => ({ ok: m.ok, reason: m.reason }))));
      const written = s.store.get(`file://${built.documentPath}`).getText();
      fs.writeFileSync(path.join(shotsDir, "written-by-create.md"), written);
      const shown = await buildPage("written", written, { "images/settings.png": picture });
      const next = await open(browser, shown, theme, { width: 900, height: 700 });
      await postThreads(shown, next);
      console.log("written page marks:", JSON.stringify(await marks(next)));
      await next.screenshot({ path: path.join(shotsDir, "after-written-file-shown-light.png") });
      await next.close();
    }
    console.log(label, theme, "problems:", JSON.stringify(page.problems));
    await page.close();
  }
}

/** Log only: one drag per picture of fixture 107, at each zoom and width mode, with the posted native frame. */
async function native(browser) {
  const markdown = fs.readFileSync(path.join(head, "test", "visual", "fixtures", "107-image-frames.md"), "utf8").replace(/\r\n/g, "\n");
  const built = await buildPage("native", markdown);
  const page = await open(browser, built, "light", { width: 900, height: 1300 });
  const pictures = ['img[alt="size"]', 'img[alt="viewbox"]', 'img[alt="none"]', 'img[alt="png"]', 'svg[aria-label="inline-viewbox"]',
    'svg[aria-label="inline-size"]', 'svg[aria-label="inline-none"]', 'img[alt="narrow"]'];
  const run = async (when) => {
    for (const selector of pictures) {
      await drag(page, selector, [0.2, 0.2], [0.6, 0.7]);
      const state = await composeState(page);
      if (!state.box) { console.log(when, selector, "no Comment box (no frame)"); continue; }
      const size = await page.locator(selector).boundingBox();
      await page.fill("[data-okf-comment-compose-input]", "x");
      await page.click("[data-okf-comment-compose-save]");
      const t = await page.evaluate(() => window.__posted.filter((m) => m.type === "previewCommentCreate").at(-1).target);
      await deliver(page, { type: "previewCommentResult", kind: "create", ok: true });
      await page.waitForSelector("[data-okf-comment-compose]", { state: "detached" });
      console.log(when, selector, `drawn ${Math.round(size.width)}x${Math.round(size.height)} native ${t.width}x${t.height} frame`, JSON.stringify(t.frames[0]));
    }
  };
  for (const zoom of [70, 200, 100]) { await zoomTo(page, zoom); await run(`zoom ${zoom}`); }
  for (let i = 0; i < 3; i += 1) {
    await page.$eval("[data-sphinx-preview-width-toggle]", (e) => e.click());
    await settle(page);
    await run(`width ${await page.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-width"))}`);
  }
  console.log("problems:", JSON.stringify(page.problems));
  await page.close();
}

/** Log only: the same drag during the load hint of the toolbar and after it. */
async function hint(browser) {
  const picture = await settingsPicture(browser);
  const built = await buildPage("hint", "![The settings page](images/settings.png)\n\n" + "Text.\n\n".repeat(30) + "", { "images/settings.png": picture });
  for (const during of [true, false]) {
    const page = await open(browser, built, "light", { width: 900, height: 700 }, during);
    const loc = page.locator("img[alt=\"The settings page\"]");
    console.log("state", during, await page.evaluate(() => ({ hint: document.documentElement.getAttribute("data-sphinx-preview-toolbar-hint"), top: document.querySelector("img").getBoundingClientRect().top, scroll: window.scrollY })));
    const r = await loc.boundingBox();
    await page.mouse.move(r.x + r.width * 0.2, r.y + r.height * 0.4);
    await page.mouse.down();
    await page.mouse.move(r.x + r.width * 0.6, r.y + r.height * 0.7, { steps: 6 });
    await page.mouse.up();
    await settle(page);
    const state = await composeState(page);
    let frame;
    if (state.box) {
      await page.fill("[data-okf-comment-compose-input]", "x");
      await page.click("[data-okf-comment-compose-save]");
      frame = await page.evaluate(() => window.__posted.filter((m) => m.type === "previewCommentCreate").at(-1).target.frames[0]);
    }
    console.log(during ? "drag during the hint:" : "drag after the hint:", "pressed at native y", 0.4 * 360, "box", state.box, "frame", JSON.stringify(frame), "picture top before", Math.round(r.y), "after", Math.round((await loc.boundingBox()).y));
    await page.close();
  }
}

(async () => {
  fs.mkdirSync(shotsDir, { recursive: true });
  const browser = await chromium.launch();
  try {
    await { saved, draw, native, hint }[mode](browser);
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(error); process.exit(1); });
