/* Renders an {include} of a paragraph holding only an image, with one tree's compiled renderer. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const [tree, dir] = process.argv.slice(2);
const from = (p) => require(path.join(tree, "out", p));
const { renderPreviewDocument } = from("src/core/render/renderPipeline");
const { createNodeFileSystem } = from("src/node-services/nodeFileSystem");

(async () => {
  fs.mkdirSync(dir, { recursive: true });
  const root = fs.realpathSync(dir);
  fs.writeFileSync(path.join(root, "part.md"), "![included](a.png)\n");
  const text = "Own.\n\n```{include} part.md\n```\n";
  const documentPath = path.join(root, "doc.md");
  fs.writeFileSync(documentPath, text);
  const rendered = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => text },
    workspaceRoot: root,
    requestId: 1,
    isWorkspaceTrusted: () => true,
  });
  console.log((rendered.html.match(/<p[^>]*>[^<]*<img[^>]*>/g) || ["no image paragraph"]).join("\n").split(root).join("<root>"));
})();
