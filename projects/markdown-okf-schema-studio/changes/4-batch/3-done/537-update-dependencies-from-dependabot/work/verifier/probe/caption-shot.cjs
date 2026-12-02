// Verifier probe (CR-537, A16): render the caption fixture of spec 3.8 through renderPreviewDocument
// and take a picture of the preview content, light and dark, with the project's own theme variables.
// usage: node caption-shot.cjs <repoRoot> <outDir> <label>
const path = require("node:path");
const fs = require("node:fs");
const [root, outDir, label] = process.argv.slice(2);
(async () => {
  require(path.join(root, "node_modules/markdown-it-myst/package.json"));
  const { renderPreviewDocument } = require(path.join(root, "out/src/core/render/renderPipeline.js"));
  const { createNodeFileSystem } = require(path.join(root, "out/src/node-services/nodeFileSystem.js"));
  const { PREVIEW_THEME_CSS } = require(path.join(root, "out/src/core/preview/previewStyles.js"));
  const { THEMES } = require(path.join(root, "out/test/visual/themes.js"));
  const { chromium } = require(path.join(root, "node_modules/playwright-core"));
  const text = [
    "```{code-block caption=\"[A](a.md) **b**\"}", "x = 1", "```", "",
    "```{code-block} python", ":caption: [A](a.md) **b**", "x = 1", "```", "",
  ].join("\n");
  const document = { uri: { scheme: "file", fsPath: path.join(root, "sphinx/tests/fixtures/sphinx-features/inline.md") }, languageId: "markdown", version: 1, getText: () => text };
  const result = await renderPreviewDocument({ files: createNodeFileSystem(), document, workspaceRoot: root, requestId: 1, documentIdentity: document.uri.fsPath, isWorkspaceTrusted: () => true });
  fs.writeFileSync(path.join(outDir, `caption-${label}.html-fragment.txt`), result.html);
  const browser = await chromium.launch();
  for (const id of ["light", "dark"]) {
    const theme = THEMES.find((t) => t.id === id);
    const vars = Object.entries(theme.variables).map(([k, v]) => `${k}: ${v};`).join("");
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>body{${vars}margin:0;padding:16px;background:var(--vscode-editor-background);color:var(--vscode-editor-foreground);font-family:var(--vscode-font-family);width:640px}${PREVIEW_THEME_CSS}</style></head><body><main>${result.html}</main></body></html>`;
    const page = await browser.newPage({ viewport: { width: 700, height: 300 } });
    await page.setContent(html);
    await page.screenshot({ path: path.join(outDir, `caption-${label}-${id}.png`), fullPage: true });
    await page.close();
  }
  await browser.close();
  const caps = [...result.html.matchAll(/<figcaption[\s\S]*?<\/figcaption>/g)].map((m) => m[0]);
  console.log(label, JSON.stringify(caps));
})();
