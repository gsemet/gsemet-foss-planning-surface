// Probe: places a diagram can sit in, comparing `plantUmlBases` with the HTML's values.
// Run from the worktree root after `npm run compile`, with --import ./scripts/register-myst-patches.mjs.
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const root = process.cwd();
const { renderPreviewSource } = require(path.join(root, "out/src/core/render/renderPipeline.js"));
const { createNodeFileSystem } = require(path.join(root, "out/src/node-services/nodeFileSystem.js"));

const dir = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "cr526-probe-")));
fs.writeFileSync(path.join(dir, "a.puml"), "@startuml\nA -> B\n@enduml\n");
fs.writeFileSync(path.join(dir, "part.md"), "```plantuml\nA -> B\n```\n");
fs.writeFileSync(path.join(dir, "empty.puml"), "");

const uml = "```{uml} a.puml\n```";
const indented = uml.split("\n").map((line) => `    ${line}`).join("\n");
const cases = {
  "top level": uml,
  "list item": `- item\n\n${indented}`,
  "quote": uml.split("\n").map((line) => `> ${line}`).join("\n"),
  "admonition": `::::{note}\n${uml}\n::::`,
  "referenced footnote": `Text[^x].\n\n[^x]: note\n\n${indented}`,
  "unreferenced footnote": `Text.\n\n[^x]: note\n\n${indented}`,
  "tab set": `::::{tab-set}\n:::{tab-item} One\n${uml}\n:::\n::::`,
  "dropdown": `::::{dropdown} More\n${uml}\n::::`,
  "include twice": "```{include} part.md\n```\n\n```{include} part.md\n```",
  "empty file": "```{uml} empty.puml\n```",
  "missing file": "```{uml} gone.puml\n```",
};

(async () => {
  try {
    for (const [name, text] of Object.entries(cases)) {
      const result = await renderPreviewSource(
        { text: `${text}\n`, documentPath: path.join(dir, "doc.md"), workspaceRoot: dir, restrictedReads: false },
        createNodeFileSystem(),
      );
      const written = [...new Set([...result.html.matchAll(/data-plantuml-base="([^"]*)"/gu)].map((match) => match[1]))];
      const relative = (values) => values.map((value) => path.relative(dir, value)).sort().join(",") || "-";
      const same = relative(written) === relative(result.plantUmlBases);
      console.log(`${same ? "same" : "DIFF"}  ${name}: html=${relative(written)} list=${relative(result.plantUmlBases)}`);
    }
  } finally {
    fs.rmSync(dir, { recursive: true, force: true });
  }
})();
