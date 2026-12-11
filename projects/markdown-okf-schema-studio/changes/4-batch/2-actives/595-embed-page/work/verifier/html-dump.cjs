// Verifier probe (CR-595): the page HTML the builders write for a VS Code resolver (no inline mode),
// nonces normalized. Run in a compiled checkout: WT=<worktree> DEST=<file> node html-dump.cjs
const path = require("node:path");
const fs = require("node:fs");
const os = require("node:os");
const WT = process.env.WT;
const req = (p) => require(path.join(WT, p));
const { renderPreviewDocument } = req("out/src/core/render/renderPipeline.js");
const { createNodeFileSystem } = req("out/src/node-services/nodeFileSystem.js");
const { buildPreviewWebviewHtml, buildStatusWebviewHtml } = req("out/src/session/webview.js");
const { fakeAssetResolver } = req("out/test/shared/fakeAssets.js");

const fence = (l, b) => "```" + l + "\n" + b + "\n```\n";
const MD = ["---", "title: Demo", "---", "# All engines", "", "Formula $a^2 + b^2$ and a [link](https://example.com/).", "",
  fence("mermaid", "flowchart LR\n  A --> B"), fence("plantuml", "@startuml\nA -> B\n@enduml"),
  fence("vega-lite", JSON.stringify({ data: { values: [{ a: "A", b: 1 }] }, mark: "bar", encoding: { x: { field: "a", type: "nominal" }, y: { field: "b", type: "quantitative" } } })),
  fence("excalidraw", "{}"), fence("drawio", "<mxfile></mxfile>"), "```ts\nconst x = 1;\n```\n"].join("\n");

(async () => {
  const workspace = path.join(os.tmpdir(), "verify-595-ws");
  fs.mkdirSync(workspace, { recursive: true });
  const documentPath = path.join(workspace, "doc.md");
  const rendered = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => MD },
    workspaceRoot: workspace, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin",
  });
  const url = (p) => "https://file+.vscode-resource.vscode-cdn.net/" + p.replaceAll("\\", "/").replace(/^[A-Za-z]:/, "").replace(/^\//, "");
  const context = { activeSourceFile: documentPath, documentId: "file:///doc.md", revision: 1, requestId: 1, previewThemeMode: "current", themeKind: 2, commentsEnabled: true };
  const out = [];
  const variants = {
    "with-bundles": fakeAssetResolver({ cspSource: "https://*.vscode-cdn.net", url, extensionRoot: "/ext" }),
    "no-bundles": fakeAssetResolver({ cspSource: "https://*.vscode-cdn.net", url }),
  };
  for (const [name, assets] of Object.entries(variants)) {
    for (const withContext of [true, false]) {
      const built = await buildPreviewWebviewHtml(createNodeFileSystem(), rendered.html, workspace, assets, withContext ? context : undefined,
        workspace, undefined, 800, true, [], "builtin");
      out.push(`==== ${name} context=${withContext} nonce-normalized`, built.html.split(built.nonce).join("NONCE"));
    }
  }
  for (const status of ["pending", "missing-source", "failure"]) {
    const html = buildStatusWebviewHtml(status, "https://*.vscode-cdn.net", "A message");
    const nonce = /nonce="([^"]+)"/.exec(html)[1];
    out.push(`==== status ${status}`, html.split(nonce).join("NONCE"));
  }
  fs.writeFileSync(process.env.DEST, out.join("\n"));
  console.log("written", out.length / 2, "pages");
})();
