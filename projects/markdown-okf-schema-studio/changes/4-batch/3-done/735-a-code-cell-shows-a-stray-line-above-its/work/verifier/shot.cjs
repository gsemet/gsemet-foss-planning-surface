// Verifier screenshot of the preview for one root (base or head), modelled on renderPage of
// test/visual/renderFixtures.ts: real renderer, sanitizer, stylesheet and preview runtime; VS Code stubbed.
// Usage (cwd = root): node --import <head>/scripts/register-myst-patches.mjs <this> <root> <headRoot> <pageDir> <png>
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [root, headRoot, pageDir, png] = process.argv.slice(2);
const own = (file) => require(path.join(root, "out", file));
const tools = createRequire(path.join(headRoot, "package.json"));

(async () => {
  fs.mkdirSync(pageDir, { recursive: true });
  // The preview runtime bundle of this root, with the options the product build uses.
  const { pageBundleOptions } = await import(pathToFileURL(path.join(root, "scripts/page-bundle.mjs")).href);
  const esbuild = tools("esbuild");
  const assets = await esbuild.build({
    absWorkingDir: root, entryPoints: ["src/core/preview/pageBuildEntry.ts"], bundle: true,
    platform: "node", target: "node20", format: "cjs", write: false, logLevel: "error",
  });
  const assetsModule = { exports: {} };
  new Function("module", "exports", "require", assets.outputFiles[0].text)(assetsModule, assetsModule.exports, tools);
  const runtime = path.join(pageDir, "preview.js");
  await esbuild.build({
    ...pageBundleOptions({ highlightLanguages: assetsModule.exports.highlightLanguages(), minify: true }),
    absWorkingDir: root, outfile: runtime, logLevel: "error",
  });

  const { renderMyst } = own("src/core/render/mystRenderer.js");
  const { rewriteSphinxHtml } = own("src/core/security/html-sanitizer.js");
  const { createPreviewResourcePolicy } = own("src/core/security/resource-policy.js");
  const { createNodeFileSystem } = own("src/node-services/nodeFileSystem.js");
  const styles = own("src/core/preview/previewStyles.js");
  const toolbar = own("src/core/preview/previewToolbar.js");
  const boot = own("src/core/protocol/bootContext.js");
  const { blankRunsMarker } = own("src/core/render/renderPipeline.js");
  const { DEFAULT_VIEW_PREFERENCES } = own("src/core/state/previewViewPreferences.js");
  const { DEFAULT_EDITING_CONFIGURATION } = own("src/core/configuration/editingConfiguration.js");
  const { THEMES } = own("test/visual/themes.js");

  // The source at the top of the specification. The document path is made up.
  const source = "```{code-cell} python\nprint(1)\n```\n";
  const sourcePath = "/demo/code-cell.md";
  const { html } = await renderMyst(source, { sourcePath });
  const policy = createPreviewResourcePolicy(createNodeFileSystem(), "/demo", "/demo", false);
  await policy.prime([]);
  const shell = `<!doctype html><html lang="en"><head><meta charset="utf-8"><title>preview</title></head><body>${html + blankRunsMarker(source)}</body></html>`;
  const rewritten = rewriteSphinxHtml(shell, {
    outputRoot: "/demo", policy, nonce: "visual-test",
    sourceMapping: { sourceFile: sourcePath, documentId: "file:///demo/code-cell.md" },
    resolveResource: () => undefined,
    resolveNavigation: (request) => ({ kind: "deferred", value: request }),
  });
  const context = {
    activeSourceFile: sourcePath, documentId: "file:///demo/code-cell.md", revision: 1, requestId: 1,
    stickyHeadingDepth: 3, initialPaletteMode: DEFAULT_EDITING_CONFIGURATION.defaultPaletteMode,
    initialViewPreferences: DEFAULT_VIEW_PREFERENCES,
  };
  const theme = THEMES.find((candidate) => candidate.id === "light");
  const vars = Object.entries(theme.variables).map(([name, value]) => `${name}: ${value};`).join("\n");
  const css = [`body {\n${vars}\n}`, styles.PREVIEW_ACCESSIBILITY_CSS, styles.PREVIEW_THEME_CSS].join("\n");
  const stub = "<script>window.acquireVsCodeApi=()=>({getState:()=>({}),setState:()=>{},postMessage:()=>{}});</script>";
  const page = rewritten.html
    .replace(/(<body(?:\s[^>]*)?>)/iu, (opening) => `${opening}${toolbar.renderPreviewToolbar()}${toolbar.renderPreviewStickyHeadings()}`)
    .replace(/<\/body>/iu, () => `${stub}<script type="application/json" ${boot.RUNTIME_CONTEXT_ATTRIBUTE}>${boot.serializeRuntimeContext(context)}</script><script src="preview.js"></script></body>`)
    .replace(/<\/head>/iu, () => `<style>${css}</style></head>`);
  const file = path.join(pageDir, "page.html");
  fs.writeFileSync(file, page, "utf8");

  const { chromium } = tools("playwright-core");
  const browser = await chromium.launch({ headless: true });
  try {
    const tab = await browser.newPage({ viewport: { width: 820, height: 340 } });
    const errors = [];
    tab.on("pageerror", (error) => errors.push(error.message));
    await tab.goto(pathToFileURL(file).href);
    await tab.waitForTimeout(1500);
    await tab.screenshot({ path: png });
    const shown = await tab.locator("#sphinx-myst-preview-content").innerText();
    console.log(JSON.stringify({ shown, errors }));
  } finally {
    await browser.close();
  }
})();
