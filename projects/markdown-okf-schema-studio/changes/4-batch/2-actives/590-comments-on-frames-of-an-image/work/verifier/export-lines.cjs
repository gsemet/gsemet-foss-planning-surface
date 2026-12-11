/* Renders pictures inside containers with one tree's renderer, then applies its export content rules. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const [tree, dir] = process.argv.slice(2);
const from = (p) => require(path.join(tree, "out", p));
const { renderPreviewDocument } = from("src/core/render/renderPipeline");
const { createNodeFileSystem } = from("src/node-services/nodeFileSystem");
const { applyContentRules } = from("src/core/export/exportContent");
const { parseFragment, serialize } = require(path.join(tree, "node_modules", "parse5"));

(async () => {
  fs.mkdirSync(dir, { recursive: true });
  const root = fs.realpathSync(dir);
  const text = "<details>\n<summary>More</summary>\n\n![inside](a.png)\n\n</details>\n\n+++\n\n![after](b.png)\n";
  const documentPath = path.join(root, "doc.md");
  fs.writeFileSync(documentPath, text);
  const rendered = await renderPreviewDocument({
    files: createNodeFileSystem(),
    document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => text },
    workspaceRoot: root,
    requestId: 1,
    isWorkspaceTrusted: () => true,
  });
  const count = (html) => (html.match(/data-okf-picture(-end)?-line/g) || []).length;
  const fragment = parseFragment(rendered.html);
  applyContentRules(fragment, () => undefined);
  console.log(`rendered: ${count(rendered.html)} picture line attributes`);
  console.log(`after export content rules: ${count(serialize(fragment))} picture line attributes`);
})();
