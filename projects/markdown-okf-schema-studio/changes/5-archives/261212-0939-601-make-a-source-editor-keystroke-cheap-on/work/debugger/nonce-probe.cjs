// Probe: does reusePageNonce keep the description of a built page when the two nonces differ?
const path = require("node:path"), fs = require("node:fs");
const root = process.cwd();
const [docPath] = process.argv.slice(2);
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
      path.dirname(docPath), undefined, 960);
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
