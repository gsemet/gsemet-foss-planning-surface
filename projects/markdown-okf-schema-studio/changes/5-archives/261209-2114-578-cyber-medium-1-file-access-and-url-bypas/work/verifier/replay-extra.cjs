// Evidence 0 replay. Usage: node replay.cjs <worktree>
const path = require("node:path");
const fs = require("node:fs");
const os = require("node:os");
const wt = process.argv[2];
const req = (p) => require(path.join(wt, "out", p));
const { renderPreviewDocument } = req("src/core/render/renderPipeline.js");
const { buildPreviewWebviewHtml, setPreviewStatus } = req("src/session/webview.js");
const { createNodeFileSystem } = req("src/node-services/nodeFileSystem.js");
const { fakeAssetResolver } = req("test/shared/fakeAssets.js");
const parse5 = require(path.join(wt, "node_modules", "parse5"));

const vectors = {
  "V1 textarea </body>": ["# T\n\n<textarea></body><img src=x></textarea>\n"],
  "V2 title element </head>": ["<title></head><img src=x></title>\n\n# T\n"],
  "V3 noscript </body>": ["# T\n\n<noscript></body><img src=x></noscript>\n"],
  "V4 template comment": ["# T\n\n<template><!-- </body><img src=x> --></template>\n"],
  "V5 svg comment": ["# T\n\n<svg><!-- </body><img src=x> --><title>a</title></svg>\n"],
  "V6 math annotation": ["# T\n\n<math><annotation encoding=\"x\"><!-- </body><img src=x> --></annotation></math>\n"],
  "V7 single-quoted attr": ["# T\n\n<div data-x='</body><img src=x>' title='<body><img src=x>'>x</div>\n"],
  "V8 unquoted attr": ["# T\n\n<div title=</body>>x</div>\n"],
  "V9 comment in details": ["# T\n\n<details><summary>s</summary>\n\n<!-- </body><img src=x> -->\n\n</details>\n"],
  "V10 html comment before front matter-ish": ["<!-- <body><img src=x> -->\n# T\n<!-- </head><img src=x> -->\n<!-- </body><img src=x> -->"],
  "V11 body tag in text": ["# T\n\n&lt;/body&gt;&lt;body&gt; <body onload=alert(1)> </body></html> <html>\n"],
};
// The trailing comment must be the last line of the document.
function walk(node, fn) { fn(node); for (const c of node.childNodes ?? []) walk(c, fn); if (node.content) walk(node.content, fn); }

(async () => {
  for (const [name, first] of Object.entries(vectors)) { if (process.argv[4] && !name.startsWith(process.argv[4])) continue;
    const dir = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "replay-")));
    const markdown = first[0];
    const file = path.join(dir, "page.md");
    fs.writeFileSync(file, markdown);
    const rendered = await renderPreviewDocument({
      files: createNodeFileSystem(),
      document: { uri: { scheme: "file", fsPath: file }, languageId: "markdown", version: 1, getText: () => markdown },
      workspaceRoot: dir, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin",
    });
    const assets = fakeAssetResolver({ cspSource: "vscode-webview://csp", url: (p) => `webview:/${p}`, extensionRoot: dir });
    const built = await buildPreviewWebviewHtml(createNodeFileSystem(), rendered.html, rendered.stage.outputDirectory, assets, {
      documentId: rendered.stage.activeDocumentIdentity, revision: 1, requestId: 1, activeSourceFile: rendered.stage.activeDocumentPath,
    }, dir, undefined, 960, true, [], "builtin");
    const final = setPreviewStatus(built.html, "success", undefined, []);
    const doc = parse5.parse(final);
    let img = 0; let html, head, body;
    walk(doc, (n) => { if (n.nodeName === "img") img++; if (n.nodeName === "html") html = n; if (n.nodeName === "head") head = n; if (n.nodeName === "body") body = n; });
    const els = (n) => n.childNodes.filter((c) => c.tagName);
    const he = els(head), be = els(body);
    const lastHead = he[he.length - 1];
    const accessOk = lastHead && lastHead.tagName === "style" && lastHead.attrs.some((a) => a.name === "data-sphinx-preview-accessibility");
    const accessCount = he.filter((e) => e.attrs.some((a) => a.name === "data-sphinx-preview-accessibility")).length;
    const firstBodyDesc = be.slice(0, 3).map((e) => e.tagName + (e.attrs.find((a) => a.name.startsWith("data-sphinx"))?.name ?? ""));
    const statusIdx = be.findIndex((e) => e.tagName === "aside" && e.attrs.some((a) => a.name === "data-sphinx-preview-status"));
    const toolbarIdx = be.findIndex((e) => e.attrs.some((a) => /toolbar/.test(a.name)));
    const lastBody = be.slice(-3).map((e) => `${e.tagName}${e.attrs.find((a) => a.name === "data-sphinx-preview-scroll-sync" || a.name.includes("context")) ? "[" + e.attrs.find((a) => a.name === "data-sphinx-preview-scroll-sync" || a.name.includes("context")).name + "]" : ""}`);
    console.log(JSON.stringify({ name, img, accessOk, accessCount, statusIdx, toolbarIdx, firstBodyDesc, lastBody }));
    if (process.argv[3] === "dump") console.log(final);
  }
})();
