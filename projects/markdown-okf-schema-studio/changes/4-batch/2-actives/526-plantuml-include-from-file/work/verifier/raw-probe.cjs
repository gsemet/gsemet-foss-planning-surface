// CR-526 Verifier: what a render lists and writes for raw HTML that carries data-plantuml-base.
// node --import ./scripts/register-myst-patches.mjs <this file> <worktree> <workspace folder>
"use strict";
const path = require("node:path");
const [worktree, ws] = process.argv.slice(2).map((p) => path.resolve(p));
const { renderPreviewDocument } = require(path.join(worktree, "out/src/core/render/renderPipeline"));
const { createNodeFileSystem } = require(path.join(worktree, "out/src/node-services/nodeFileSystem"));
const doc = path.join(ws, "docs", "release-flow.md");
const base = path.join(ws, "docs", "private", "notes.puml");
const text = [
  "# Raw",
  "",
  "```{uml} diagrams/flow.puml",
  "```",
  "",
  `<div class="myst-plantuml-diagram" data-plantuml-base="${base}">@startuml`,
  "!include names.puml",
  "@enduml</div>",
  "",
  `<div data-plantuml-base="${base}">plain raw block</div>`,
  "",
  `Inline <span data-plantuml-base="${base}">raw span</span> text.`,
  "",
].join("\n");
const user = require("node:os").userInfo().username;
const scrub = (s) => String(s)
  .split(ws.replace(/\\/g, "\\\\")).join("<ws>").split(ws).join("<ws>").split(ws.replace(/\\/g, "/")).join("<ws>")
  .split(user).join("<user>");
renderPreviewDocument({
  files: createNodeFileSystem(), document: { uri: { scheme: "file", fsPath: doc }, languageId: "markdown", getText: () => text },
  workspaceRoot: ws, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin",
}).then((r) => {
  console.log("plantUmlBases:", scrub(JSON.stringify(r.stage.plantUmlBases)));
  for (const m of r.html.matchAll(/<[^>]*data-plantuml-base[^>]*>/g)) console.log("tag carrying the attribute:", scrub(m[0]).slice(0, 300));
  for (const word of ["plain raw block", "raw span", "names.puml"]) {
    const i = r.html.indexOf(word);
    console.log(`around ${JSON.stringify(word)}:`, i < 0 ? "absent" : scrub(r.html.slice(Math.max(0, i - 220), i + 60)).replace(/\n/g, " "));
  }
});
