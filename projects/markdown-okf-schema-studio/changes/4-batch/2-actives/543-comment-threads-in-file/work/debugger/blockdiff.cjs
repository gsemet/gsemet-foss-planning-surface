// Which top-level blocks the keyed morph rebuilds for a given edit, and why.
// Usage: node --import ./scripts/register-myst-patches.mjs blockdiff.cjs <root with compiled out/> <save|addline|word|addtop>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const ROOT = path.resolve(process.argv[2]);
// playwright-core and esbuild come from the node_modules of the folder the probe runs in
const WT = process.cwd();
const req = createRequire(WT + "/package.json");
const { chromium } = req("playwright-core");
const out = (p) => require(path.join(ROOT, "out", p));
const tryOut = (p) => { try { return out(p); } catch { return undefined; } };
const { renderPreviewDocument } = out("src/core/render/renderPipeline");
const { createNodeFileSystem } = out("src/node-services/nodeFileSystem");
const { planContentPatch } = out("src/core/preview/contentPatch");
const { buildPreviewWebviewHtml } = out("src/session/webview");
const { PERF547_FILE, perf547Document } = out("test/probe/perf547Document");
const { fakeAssetResolver } = out("test/shared/fakeAssets");
const { pathToFileURL } = require("node:url");
const morph = tryOut("src/page/modules/contentMorph");
const placement = tryOut("src/core/comments/inFilePlacement");
const textEdit = tryOut("src/core/edits/textEdit");

(async () => {
  const root = fs.mkdtempSync(path.join(process.env.PROBE_TMP, "diff-"));
  const files = perf547Document();
  for (const [rel, content] of Object.entries(files)) {
    fs.mkdirSync(path.dirname(path.join(root, rel)), { recursive: true });
    fs.writeFileSync(path.join(root, rel), content);
  }
  const documentPath = path.join(root, PERF547_FILE);
  const markdown = files[PERF547_FILE];
  const assets = fakeAssetResolver({ cspSource: "file:", url: (p) => pathToFileURL(p).href, extensionRoot: root });
  const bundle = { ...assets, bundleUri: () => undefined };
  const build = async (text, revision) => {
    const r = await renderPreviewDocument({ files: createNodeFileSystem(), document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: revision, getText: () => text }, workspaceRoot: root, requestId: revision, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin" });
    return (await buildPreviewWebviewHtml(createNodeFileSystem(), r.html, root, bundle, { activeSourceFile: documentPath, documentId: pathToFileURL(documentPath).toString(), revision, requestId: revision, previewThemeMode: "current", commentsEnabled: true, initialViewPreferences: { zoom: 100, widthMode: "auto", toc: false, incomingChanges: true, comments: true, toolbarCollapsed: true } }, root, undefined, 670, true, [], "builtin")).html;
  };
  const kind = process.argv[3];
  let text = markdown;
  if (kind === "save") {
    const lines = markdown.split("\n");
    // the second long plain paragraph, as the probe selects it
    const index = lines.map((l, i) => [l, i]).filter(([l]) => l.length > 200 && !/^[\s|>\-*#`:<\[]/.test(l))[1][1];
    const planned = await placement.planNewThread(markdown, { kind: "block", line: index + 1, endLine: index + 1 },
      { id: "t_0000000f", resolved: false, comments: [{ id: "c_0000000f", author: "Ada", createdAt: "2026-11-26T10:00:00.000Z", body: "x" }] });
    if (planned.refused) throw new Error("refused " + planned.refused);
    text = textEdit.applyTextEdits(markdown, planned.edits);
  } else if (kind === "addline") {
    const at = markdown.indexOf("## Section 2 ");
    text = markdown.slice(0, at) + "One more paragraph.\n\n" + markdown.slice(at);
  } else if (kind === "word") {
    const at = markdown.indexOf(" closes this part", markdown.indexOf("marker3alpha"));
    text = markdown.slice(0, at) + " finishes this part" + markdown.slice(at + " closes this part".length);
  }
  const before = await build(markdown, 1);
  const after = await build(text, 2);
  const plan = planContentPatch(before, after);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const split = (html, whole) => page.evaluate(([h, w]) => {
    let nodes;
    if (w) nodes = new DOMParser().parseFromString(h, "text/html").getElementById("sphinx-myst-preview-content").children;
    else { const t = document.createElement("template"); t.innerHTML = h; nodes = t.content.children; }
    return [...nodes].map((n) => n.outerHTML);
  }, [html, whole]);
  const a = await split(before, true);
  const b = await split(plan.contentHtml, false);
  await browser.close();
  fs.rmSync(root, { recursive: true, force: true });
  // EXTRA_ATTRS: attributes also left out of the key, to see what still differs after a candidate
  const extra = (process.env.EXTRA_ATTRS ?? "").split(",").filter(Boolean);
  const key = (h) => extra.reduce((t, n) => t.replace(new RegExp(` ${n}="[^"]*"`, "gu"), ""), morph.morphKey(h));
  const available = new Map();
  a.forEach((h) => available.set(key(h), (available.get(key(h)) ?? 0) + 1));
  const rebuilt = [];
  b.forEach((h, i) => { const k = key(h); if (available.get(k) > 0) available.set(k, available.get(k) - 1); else rebuilt.push([i, h]); });
  console.log(`${kind}: blocks before ${a.length}, after ${b.length}, rebuilt ${rebuilt.length}`);
  // For the rebuilt blocks, the differences against the old block with the same text.
  const text_ = (h) => h.replace(/<[^>]*>/g, "");
  const reasons = new Map();
  for (const [i, h] of rebuilt) {
    const old = a.find((x) => text_(x) === text_(h) && x.slice(0, 4) === h.slice(0, 4));
    if (!old) { reasons.set("new block: " + h.slice(0, 120), 1); continue; }
    const x = key(old), y = key(h);
    let p = 0; while (p < x.length && x[p] === y[p]) p++;
    const norm = (s) => s.slice(Math.max(0, p - 60), p + 50).replace(/\s+/g, " ");
    const tag = (/([a-zA-Z-]+)="[^"]*$/.exec(y.slice(0, p)) ?? [])[1] ?? "?";
    const id = `${h.slice(0, 4)} differs in ${tag}`;
    if (!reasons.has(id)) reasons.set(id, { count: 0, old: norm(x), new: norm(y) });
    reasons.get(id).count++;
  }
  for (const [k, v] of reasons) console.log("  " + k + " " + JSON.stringify(v));
})().catch((e) => { console.error(String(e).slice(0, 2000)); process.exit(1); });
