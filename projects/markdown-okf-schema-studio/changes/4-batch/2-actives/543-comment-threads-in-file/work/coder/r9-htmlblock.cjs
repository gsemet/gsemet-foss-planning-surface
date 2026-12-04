// CR-543 round 9: whole-block threads (not changed this round) on a raw HTML block and a footnote
// definition of plain text: which marker elements does Studio's HTML keep? Reads only.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r9-htmlblock.cjs <worktree>
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const lib = (name) => require(path.join(WT, "out", name));
const { renderMyst } = lib("src/core/render/mystRenderer.js");
const { planNewThread } = lib("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = lib("src/core/edits/textEdit.js");

const THREAD = { id: "t_probe001", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00Z", body: "?" }] };
const CASES = [
  ["Intro.\n\n<div>hello</div>\n\nAfter.\n", 3],
  ["Intro.\n\n<p align=\"center\"><img src=\"a.png\" alt=\"alt\"></p>\n\nAfter.\n", 3],
  ["x[^1]\n\n[^1]: Plain text.\n", 3],
];

(async () => {
  for (const [source, line] of CASES) {
    const placed = await planNewThread(source, { kind: "block", line, endLine: line }, THREAD);
    const written = applyTextEdits(source, placed.edits);
    const { html } = await renderMyst(written);
    console.log(`${JSON.stringify(source)} start=${html.includes("data-okf-comment-start")} end=${html.includes("data-okf-comment-end")}`);
  }
})().catch((error) => { console.error(error); process.exit(1); });
