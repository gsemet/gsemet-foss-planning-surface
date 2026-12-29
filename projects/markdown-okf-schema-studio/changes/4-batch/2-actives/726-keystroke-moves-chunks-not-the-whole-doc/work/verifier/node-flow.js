// Desktop path: Node render worker, real files on disk, a document of more than 256 chunks. After
// each edit and each image added or removed, the content built from the chunks with the caches kept
// from the earlier steps is compared with the whole-page sanitizing of a whole render.
// Usage, from <worktree>: node --import ./scripts/register-myst-patches.mjs node-flow.js <worktree>
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const crypto = require("node:crypto");

const worktree = path.resolve(process.argv[2]);
const load = (file) => require(path.join(worktree, "out", file));
const { renderPreviewDocument, blankRunsMarker } = load("src/core/render/renderPipeline.js");
const { renderSinglePass } = load("src/core/render/mystRenderer.js");
const { loadEngine } = load("src/core/render/mystEngine.js");
const { buildPreviewWebviewHtml } = load("src/session/webview.js");
const { pageText } = load("src/core/preview/pageParts.js");
const { extractMainContent } = load("src/core/preview/contentPatch.js");
const { createWorkerRenderer } = load("src/node-services/renderWorker.js");
const { createNodeFileSystem } = load("src/node-services/nodeFileSystem.js");
const { sections } = load("test/core/render/incrementalCorpus.js");
const { fakeAssetResolver } = load("test/shared/fakeAssets.js");
const atHead = fs.existsSync(path.join(worktree, "out/src/core/render/chunkedContent.js"));

const assets = fakeAssetResolver({ cspSource: "vscode-webview://csp", url: (file) => `webview://${path.basename(file)}` });
const files = createNodeFileSystem();
const root = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "flow-")));

function textWith(state) {
  const parts = sections(2400);
  parts.splice(2, 0, "![first](pic-a.png)\n");
  parts.splice(1200, 0, '![middle](pic-b.png)\n\n<img src="pic-e.png" alt="raw">\n');
  parts.splice(parts.length - 2, 0, "```{figure} pic-c.png\nA caption.\n```\n");
  if (state.added) parts.splice(1800, 0, "A new block.\n\n![new](pic-d.png)\n");
  let text = parts.join("\n");
  for (let k = 0; k < state.words; k += 1) {
    text = text.replace(`Body paragraph ${[120, 10, 2390, 1500, 30, 700, 60, 280, 1900, 80, 100][k]} `, `Body sentence number ${k} `);
  }
  return text;
}

const stable = (content) => content.replace(/nonce-[A-Za-z0-9+/=_-]+|nonce="[^"]*"/g, "nonce");
const main = (page) => stable(extractMainContent(page).inner);
const sha = (value) => crypto.createHash("sha256").update(value).digest("hex").slice(0, 12);

(async () => {
  const worker = createWorkerRenderer();
  const state = { words: 0, added: false };
  const present = new Set(["pic-a.png"]);
  const names = ["pic-a.png", "pic-b.png", "pic-c.png", "pic-d.png", "pic-e.png"];
  let failed = 0;
  let version = 0;
  const step = async (label, mutate) => {
    mutate();
    for (const name of names) {
      const file = path.join(root, name);
      if (present.has(name)) fs.writeFileSync(file, "png"); else fs.rmSync(file, { force: true });
    }
    const text = textWith(state);
    version += 1;
    const result = await renderPreviewDocument({
      files, document: { uri: { scheme: "file", fsPath: path.join(root, "doc.md") }, languageId: "markdown", version, getText: () => text },
      workspaceRoot: root, requestId: version, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin", renderSource: worker.render,
    });
    const chunked = { chunks: result.htmlChunks, blankRunsHtml: result.blankRunsHtml || "" };
    const context = [files, undefined, root, assets, undefined, root, undefined, undefined, [], "host", false];
    context[1] = atHead ? undefined : result.html;
    const warm = await buildPreviewWebviewHtml(...context, chunked);
    context[1] = (await renderSinglePass(text, undefined, await loadEngine())).html + blankRunsMarker(text);
    const whole = await buildPreviewWebviewHtml(...context);
    const left = main(pageText(warm));
    const right = main(pageText(whole));
    const shown = names.filter((name) => left.includes(`webview://${name}`));
    const wanted = names.filter((name) => present.has(name) && (name !== "pic-d.png" || state.added));
    const diagnostics = (built) => built.diagnostics.map((entry) => entry.message.replace(root, "ROOT")).sort();
    const same = left === right && JSON.stringify(diagnostics(warm)) === JSON.stringify(diagnostics(whole))
      && JSON.stringify(shown) === JSON.stringify(wanted);
    if (!same) failed += 1;
    console.log(`STEP ${label} | ${same ? "equals the whole render" : "DIFFERS"} | content sha ${sha(left)} | ${chunked.chunks.length} chunks, ${text.length} chars | built from chunks ${warm.sanitizedChunks !== undefined} | pictures ${shown.join(",")} | ${diagnostics(warm).length} diagnostics`);
    if (!same) {
      let at = 0; while (at < left.length && left[at] === right[at]) at += 1;
      console.log(`  content equal ${left === right} at ${at}: chunks ${JSON.stringify(left.slice(Math.max(0, at - 120), at + 120))}`);
      console.log(`  content whole  ${JSON.stringify(right.slice(Math.max(0, at - 120), at + 120))}`);
      console.log(`  diag chunks ${JSON.stringify(diagnostics(warm))}`);
      console.log(`  diag whole  ${JSON.stringify(diagnostics(whole))}`);
    }
    result.stage.dispose();
  };
  try {
    await step("load", () => {});
    await step("one word", () => { state.words = 1; });
    await step("file pic-b added", () => { present.add("pic-b.png"); });
    await step("files pic-c and pic-e added, one word", () => { present.add("pic-c.png"); present.add("pic-e.png"); state.words = 2; });
    await step("file pic-a removed, one word elsewhere", () => { present.delete("pic-a.png"); state.words = 3; });
    await step("new block with a picture", () => { present.add("pic-d.png"); state.added = true; state.words = 4; });
    await step("file pic-d removed", () => { present.delete("pic-d.png"); });
    await step("block removed", () => { state.added = false; state.words = 5; });
    await step("file pic-a back", () => { present.add("pic-a.png"); state.words = 6; });
    await step("file pic-b removed", () => { present.delete("pic-b.png"); });
    console.log(`failed steps: ${failed}; worker renders ${worker.stats().workerRenders}, fallback ${worker.stats().fallbackRenders}`);
  } finally {
    worker.dispose();
    fs.rmSync(root, { recursive: true, force: true });
  }
  process.exitCode = failed ? 1 : 0;
})();
