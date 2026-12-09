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
  // The six vectors of the spec (markdown, through the shipped pipeline).
  "meta content </head>": ['<meta name="a" content="</head><img src=x>">\n\n# Title\n\ntext\n'],
  "meta content <body>": ['<meta name="a" content="<body><img src=x>">\n\n# Title\n\ntext\n'],
  "meta content </body>": ['<meta name="a" content="</body><img src=x>">\n\n# Title\n\ntext\n'],
  "head comment </head>": ["<!-- </head><img src=x> -->\n\n# Title\n\ntext\n"],
  "head comment <body>": ["<!-- <body><img src=x> -->\n\n# Title\n\ntext\n"],
  "trailing comment </body>": ["# Title\n\ntext\n\n<!-- </body><img src=x> -->\n"],
  // Extra vectors (not in the spec): a fake tag in a body attribute and in an inline comment.
  "extra: a title attribute </body>": ['<a title="</body><img src=x>">x</a>\n'],
  "extra: a title attribute <body>": ['<span title="<body><img src=x>">x</span>\n'],
  "extra: a title attribute </head>": ['<a title="</head><img src=x>">x</a>\n'],
  "extra: inline comment </body>": ["text <!-- </body><img src=x> --> more\n"],
  "extra: multi-line comment </body>": ["# T\n\n<!--\n</body><img src=x>\n-->\n"],
};
// The trailing comment must be the last line of the document.
function walk(node, fn) { fn(node); for (const c of node.childNodes ?? []) walk(c, fn); if (node.content) walk(node.content, fn); }

(async () => {
  for (const [name, first] of Object.entries(vectors)) {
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
