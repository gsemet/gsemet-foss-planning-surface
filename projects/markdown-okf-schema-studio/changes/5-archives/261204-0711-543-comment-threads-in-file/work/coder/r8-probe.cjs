// CR-543 round 8: where planNewThread writes the start marker of a comment that starts at the start
// of the block "Alpha", after each kind of preceding line. Reads the project only; writes nothing.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r8-probe.cjs <worktree>
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const out = (p) => require(path.join(WT, "out", p));
const { planNewThread } = out("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = out("src/core/edits/textEdit.js");

const ID = "t_probe001";
const S = `<!-- COMMENT:${ID}:start -->`;
const NEXT = "\nAlpha beta gamma.\n";

const CASES = {
  "start of the document": "Alpha beta gamma.\n",
  "front matter": "---\ntitle: T\n---\n" + NEXT,
  "fenced code block": "```js\nlet a;\n```\n" + NEXT,
  "fenced code block, no blank line": "```js\nlet a;\n```\nAlpha beta gamma.\n",
  "tilde code block": "~~~\ncode\n~~~\n" + NEXT,
  "indented code block": "Intro.\n\n    code\n" + NEXT,
  "colon directive": ":::{note}\nBody.\n:::\n" + NEXT,
  "backtick directive": "```{note}\nBody.\n```\n" + NEXT,
  "mermaid": "```mermaid\ngraph TD; A-->B\n```\n" + NEXT,
  "display math": "$$\na = b\n$$\n" + NEXT,
  "table, outer pipes": "| A | B |\n| --- | --- |\n| x | y |\n" + NEXT,
  "table, no outer pipes": "A | B\n--- | ---\nx | y\n" + NEXT,
  "thematic break": "Intro.\n\n***\n" + NEXT,
  "HTML block": "<div>\nraw\n</div>\n" + NEXT,
  "HTML comment": "<!-- hidden -->\n" + NEXT,
  "link reference definition": "See [a].\n\n[a]: https://example.com\n" + NEXT,
  "target label": "Intro.\n\n(my-label)=\n" + NEXT,
  "MyST comment": "Intro.\n\n% hidden\n" + NEXT,
  "setext heading": "Title\n=====\n" + NEXT,
  "ATX heading": "## Title\n" + NEXT,
  "paragraph": "Intro text.\n" + NEXT,
  "list": "- one\n- two\n" + NEXT,
  "quote": "> quoted\n" + NEXT,
  "another thread's block": "Old text.\n\n<!-- COMMENT:t_other001:thread\n<comment id=\"c_other001\" name=\"Ada\" date=\"2026-12-04T10:00:00.000Z\">\nHm?\n</comment>\n-->\n" + NEXT,
  "fenced code block, then a list item": "```js\nlet a;\n```\n\n- Alpha beta gamma.\n",
};

(async () => {
  for (const [name, source] of Object.entries(CASES)) {
    const s = source.indexOf("Alpha");
    const placed = await planNewThread(source, { kind: "offsets", start: s, end: s + "Alpha beta".length },
      { id: ID, resolved: false, comments: [{ id: "c_probe001", author: "Ada", createdAt: "2026-12-04T10:00:00.000Z", body: "Why?" }] });
    if (placed.refused) {
      console.log(`${name}: REFUSED`);
      continue;
    }
    const line = applyTextEdits(source, placed.edits).split("\n").find((text) => text.includes(S));
    console.log(`${name}: ${line.trim() === S ? "OWN LINE" : line.startsWith(S) ? "START OF THE BLOCK'S LINE" : "END OF A LINE"} ${JSON.stringify(line)}`);
  }
})().catch((error) => { console.error(error); process.exit(1); });
