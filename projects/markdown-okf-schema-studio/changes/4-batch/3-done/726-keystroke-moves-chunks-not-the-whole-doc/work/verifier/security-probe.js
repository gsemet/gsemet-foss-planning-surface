// Security decisions at two builds: a chunked document holding hostile HTML, built several times with
// the caches kept while pictures are added and removed. Prints, for each step, the sanitized content,
// what it loads or links, and the diagnostics, from the chunked pass and from the whole-page pass.
// Usage, from <tree>: node --import ./scripts/register-myst-patches.mjs security-probe.js <tree>
"use strict";
const path = require("node:path");
const crypto = require("node:crypto");

const tree = path.resolve(process.argv[2]);
const load = (file) => require(path.join(tree, "out", file));
const { buildPreviewWebviewHtml } = load("src/session/webview.js");
const { pageText } = load("src/core/preview/pageParts.js");
const { extractMainContent } = load("src/core/preview/contentPatch.js");
const { wholeRenderedHtml } = load("src/core/render/chunkedContent.js");
const { renderPreviewSource } = load("src/core/render/renderPipeline.js");
const { embed, injectIntoChunk } = load("test/core/render/incrementalCorpus.js");
const { fakeAssetResolver } = load("test/shared/fakeAssets.js");
const { createPlatformMemoryFileSystem } = load("test/shared/memoryHostPaths.js");

const workspace = path.resolve("/workspace/chunked");
const assets = fakeAssetResolver({ cspSource: "vscode-webview://csp", url: (file) => `webview://${path.basename(file)}` });

const HOSTILE = [
  '<img src="https://evil.example/x.png"><img src="//evil.example/y.png"><img src="../outside.png">',
  '<img src="%2e%2e/outside.png"><img src="/abs.png"><img src="a%5Cb.png"><img src="file:///etc/passwd">',
  '<img src="data:image/png;base64,AAAA"><img src="missing.png"><img src="pic.png" onerror="alert(1)">',
  '<a href="javascript:alert(1)">j</a> <a href="command:workbench.action.x">c</a> <a href="vscode://x/y">v</a>',
  '<a href="https://ok.example/">o</a><iframe src="https://evil.example/"></iframe>',
  '<object data="o.svg"></object><form action="https://evil.example/"><button>b</button></form>',
  '<img src="pic.png" srcset="second.png 1x, https://evil.example/z.png 2x"><video poster="../outside.png"></video>',
].join("");
const DOCUMENT_LEVEL = '<script>alert(2)</script><link rel="stylesheet" href="s.css"><base href="https://evil.example/">';

const sha = (value) => crypto.createHash("sha256").update(value).digest("hex").slice(0, 12);
const content = (page) => extractMainContent(pageText(page)).inner.replace(/nonce-[A-Za-z0-9+/=_-]+|nonce="[^"]*"/g, "nonce");

(async () => {
  const files = createPlatformMemoryFileSystem();
  files.addDirectory(workspace);
  files.addFile(path.resolve("/workspace/outside.png"), "image");
  const output = await renderPreviewSource(
    { text: embed("![picture](pic.png)", "middle", "picture"), documentPath: path.join(workspace, "doc.md"), workspaceRoot: workspace, restrictedReads: false },
    createPlatformMemoryFileSystem(),
  );
  const last = output.htmlChunks.length - 1;
  const middle = Math.floor(last / 2);
  const variants = {
    chunked: [0, middle, last].reduce((chunks, at) => injectIntoChunk(chunks, at, HOSTILE), output.htmlChunks),
    fallback: injectIntoChunk(injectIntoChunk(output.htmlChunks, 0, HOSTILE), last, DOCUMENT_LEVEL + HOSTILE),
  };
  const present = (name, on) => (on ? files.addFile(path.join(workspace, name), "image") : files.delete(path.join(workspace, name)));
  const steps = [
    ["both pictures", async () => { present("pic.png", true); present("second.png", true); }],
    ["again", async () => {}],
    ["pic removed", async () => { await present("pic.png", false); }],
    ["again", async () => {}],
    ["pic back, missing.png added", async () => { present("pic.png", true); present("missing.png", true); }],
    ["all removed", async () => { for (const name of ["pic.png", "second.png", "missing.png"]) await present(name, false); }],
  ];
  const describe = (built) => {
    const html = content(built);
    const loads = [...new Set([...html.matchAll(/\s(?:src|srcset|href|poster|data|action)="([^"]*)"/g)].map((m) => m[1]).filter((v) => !v.startsWith("#")))].sort();
    const active = (html.match(/<script|<iframe|<object|<form|<base|<link|<[^>]*\s(?:on\w+=|(?:href|src|action|data)="(?:javascript|command|vscode):)/gi) || []).sort();
    const diagnostics = built.diagnostics.map((d) => `${d.code} ${d.value ?? ""}`).sort();
    return { content: sha(html), loads, active, diagnostics };
  };
  const result = [];
  for (const [variant, chunks] of Object.entries(variants)) {
    for (const [label, mutate] of steps) {
      await mutate();
      const rendered = { chunks, blankRunsHtml: output.blankRunsHtml ?? "" };
      const built = await buildPreviewWebviewHtml(files, undefined, workspace, assets, undefined, workspace,
        undefined, undefined, [], "host", false, rendered);
      const whole = await buildPreviewWebviewHtml(files, wholeRenderedHtml({ htmlChunks: chunks, blankRunsHtml: rendered.blankRunsHtml }),
        workspace, assets, undefined, workspace);
      result.push({ variant, label, fromChunks: built.sanitizedChunks !== undefined, chunked: describe(built), whole: describe(whole) });
    }
  }
  process.stdout.write(JSON.stringify(result, undefined, 1));
})();
