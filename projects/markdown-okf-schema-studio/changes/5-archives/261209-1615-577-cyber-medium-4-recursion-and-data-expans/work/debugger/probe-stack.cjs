// usage (from worktree): node [--stack-size=N] --import ./scripts/register-myst-patches.mjs <this> [svg|ctx|both] [svgDepth] [ctxDepth]
const inspector = require("node:inspector");
const fs = require("node:fs"), os = require("node:os"), path = require("node:path");
const mode = process.argv[2] ?? "both";
const svgN = Number(process.argv[3] ?? 20000), ctxN = Number(process.argv[4] ?? 4000);
const { Worker } = require("node:worker_threads");
new Worker(path.join(__dirname,"probe-worker.cjs"));
const root = process.cwd();
const { renderPreviewDocument } = require(path.join(root, "out/src/core/render/renderPipeline"));
const { buildPreviewWebviewHtml } = require(path.join(root, "out/src/session/webview"));
const { fakeAssetResolver } = require(path.join(root, "out/test/shared/fakeAssets"));
const { createNodeFileSystem } = require(path.join(root, "out/src/node-services/nodeFileSystem"));
(async () => {
  await new Promise(r=>setTimeout(r,1500));
  const directory = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "probe-")));
  let md = "";
  if (mode !== "ctx") md += `\`\`\`svg\n<svg>${"<g>".repeat(svgN)}${"</g>".repeat(svgN)}</svg>\n\`\`\`\n\n`;
  if (mode !== "svg") md += `${"<ctx-x>\n".repeat(ctxN)}body\n${"</ctx-x>\n".repeat(ctxN)}`;
  const p = path.join(directory, "page.md"); fs.writeFileSync(p, md);
  let stage = "render";
  try {
    const r = await renderPreviewDocument({ files: createNodeFileSystem(), document: { uri: { scheme: "file", fsPath: p }, languageId: "markdown", version: 1, getText: () => md }, workspaceRoot: directory, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin" });
    stage = "build";
    const assets = fakeAssetResolver({ cspSource: "vscode-webview://csp", url: (f) => `webview:/${f}`, extensionRoot: directory });
    const h = (await buildPreviewWebviewHtml(createNodeFileSystem(), r.html, directory, assets, undefined, undefined, undefined, undefined, true, [], "builtin")).html;
    console.log(mode, "OK; marker:", h.includes("[Content cut: nesting is too deep for the preview.]"));
  } catch (e) { console.log(mode, "FAILED at", stage, e.name, e.message); }
  fs.rmSync(directory, { recursive: true, force: true });
  await new Promise(r=>setTimeout(r,1500)); process.exit(0);
})();
