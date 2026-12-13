// Probe: does reusePageNonce keep the description of a built page when the two nonces differ?
const path = require("node:path"), fs = require("node:fs");
const root = process.cwd();
const { perfComplexDocument } = require(path.join(root, "out/test/probe/perfComplexDocument"));
const { analyzeFrontmatter } = require(path.join(root, "out/src/core/frontmatter/okfFrontmatter"));
const { nodeSchemaFiles } = require(path.join(root, "out/src/node-services/schemaFiles"));
const gen = perfComplexDocument("500k","mix");
const dir = process.argv[2]; fs.mkdirSync(dir,{recursive:true});
for (const [n,c] of Object.entries(gen.files)) { fs.mkdirSync(path.dirname(path.join(dir,n)),{recursive:true}); fs.writeFileSync(path.join(dir,n), c); }
const docPath = path.join(dir, "report.md");
const { renderPreviewDocument } = require(path.join(root, "out/src/core/render/renderPipeline"));
const { buildPreviewWebviewHtml } = require(path.join(root, "out/src/session/webview"));
const { createNodeFileSystem } = require(path.join(root, "out/src/node-services/nodeFileSystem"));
const { fakeAssetResolver } = require(path.join(root, "out/test/shared/fakeAssets"));
const { reusePageNonce, planContentPatch } = require(path.join(root, "out/src/core/preview/contentPatch"));
const { setPageStatus } = require(path.join(root, "out/src/core/preview/previewStatus"));
const { pageForPlan } = require(path.join(root, "out/src/core/preview/pageDescription"));
const { parsedPageCount } = require(path.join(root, "out/src/core/preview/pageParseCounter"));
const assets = fakeAssetResolver({ cspSource: "vscode-webview://csp", url: (p) => "file://vscode-webview://resource" + p, extensionRoot: "C:/ext-root" });
(async () => {
  const text = fs.readFileSync(docPath, "utf8");
  const build = async (version) => {
    const result = await renderPreviewDocument({ files: createNodeFileSystem(), document: { uri: { scheme: "file", fsPath: docPath }, languageId: "markdown", version, getText: () => text }, workspaceRoot: path.dirname(docPath), requestId: version, isWorkspaceTrusted: () => true });
    return buildPreviewWebviewHtml(createNodeFileSystem(), result.html, result.stage.outputDirectory, assets,
      { documentId: result.stage.activeDocumentIdentity, revision: version, requestId: version, activeSourceFile: result.stage.activeDocumentPath },
      path.dirname(docPath), (() => { const fm = analyzeFrontmatter({ schemaFiles: nodeSchemaFiles, filePath: docPath, sourceText: text, stopDir: path.dirname(docPath), allowSchemaResolution: false, strictAdditionalProperties: false }); return fm && fm.present ? { result: fm, tableEnabled: true } : undefined; })(), 960);
  };
  const first = await build(1), second = await build(2);
  console.log("nonces", first.nonce.length, second.nonce.length, first.nonce !== second.nonce, "described", !!first.description, !!second.description);
  const loaded = setPageStatus(first, "success");
  console.log("loaded described", !!loaded.description);
  const page = setPageStatus(second, "success");
  console.log("new described", !!page.description);
  const before = parsedPageCount();
  console.log("plan 1", !!planContentPatch(pageForPlan(loaded), pageForPlan(page)), "parses", parsedPageCount() - before);
  const recorded = reusePageNonce(page, second.nonce, first.nonce);
  console.log("after reusePageNonce described:", !!recorded.description);
  const tail = page.html.slice(page.description.contentEnd, page.description.contentEnd + 60);
  console.log("48 chars after content:", JSON.stringify(page.html.slice(page.description.contentEnd, page.description.contentEnd + 48)));
})().catch((e) => { console.error(e); process.exit(1); });
// --- proposed fix, applied here only (not in the project): build the description directly.
(async () => {
  const { trueDescription } = require(path.join(root, "out/src/core/preview/pageDescription"));
  const reuseNonce = (h, n, l) => (n === "" || l === "" ? h : h.replaceAll(n, () => l));
  const fixed = (page, nonce, loadedNonce) => {
    const html = reuseNonce(page.html, nonce, loadedNonce);
    const d = trueDescription(page.html, page.description);
    if (!d) return { html };
    const start = reuseNonce(page.html.slice(0, d.contentStart), nonce, loadedNonce).length;
    const end = html.length - reuseNonce(page.html.slice(d.contentEnd), nonce, loadedNonce).length;
    return { html, description: { html, contentStart: start, contentEnd: end, key: d.key } };
  };
  const text = fs.readFileSync(path.join(process.argv[2], "report.md"), "utf8");
  const build = async (version) => {
    const result = await renderPreviewDocument({ files: createNodeFileSystem(), document: { uri: { scheme: "file", fsPath: path.join(process.argv[2], "report.md") }, languageId: "markdown", version, getText: () => text }, workspaceRoot: process.argv[2], requestId: version, isWorkspaceTrusted: () => true });
    return buildPreviewWebviewHtml(createNodeFileSystem(), result.html, result.stage.outputDirectory, assets,
      { documentId: result.stage.activeDocumentIdentity, revision: version, requestId: version, activeSourceFile: result.stage.activeDocumentPath }, process.argv[2], undefined, 960);
  };
  const a = await build(11), b = await build(12), c = await build(13);
  const loaded0 = setPageStatus(a, "success");
  const p1 = setPageStatus(b, "success");
  const rec = fixed(p1, b.nonce, a.nonce);               // record after patch 1 (loaded nonce kept)
  const p2 = setPageStatus(c, "success");
  const n0 = parsedPageCount();
  const plan = planContentPatch(pageForPlan(rec), pageForPlan(p2));
  console.log("FIXED record described:", !!rec.description, "| plan patch:", !!plan, "| parses by plan:", parsedPageCount() - n0);
  const rec0 = reusePageNonce(p1, b.nonce, a.nonce);
  const n1 = parsedPageCount();
  planContentPatch(pageForPlan(rec0), pageForPlan(p2));
  console.log("CURRENT record described:", !!rec0.description, "| parses by plan:", parsedPageCount() - n1);
})();
