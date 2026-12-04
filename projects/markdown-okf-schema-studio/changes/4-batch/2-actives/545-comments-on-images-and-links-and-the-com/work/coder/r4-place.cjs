// One placement as the unit tests post it. Run from the worktree root:
// node --import ./scripts/register-myst-patches.mjs <this>
const path = require("path");
const req = (p) => require(path.join(process.cwd(), "out", p));
const { planNewThread } = req("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = req("src/core/edits/textEdit.js");
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "why?" }] };
const selected = (line, text, words) => {
  const from = text.indexOf(words);
  const edge = (offset) => ({ line, endLine: line + text.split("\n").length - 1, text, offset });
  return { kind: "range", start: edge(from), end: edge(from + words.length) };
};
const L = "Second plain words here";
(async () => {
  for (const [source, selection] of [
    ["Intro.\n\nends with plain words\\\n<div>raw</div>\n\nAfter.\n", selected(3, "ends with plain words\\", "plain words")],
    ["Intro.\n\nends with plain words\\\n<div>raw</div>\n\nAfter.\n", selected(3, "ends with plain words\\", "words")],
    [`x[^1]\n\n[^1]: First.\n\n    | H | I |\n    | - | - |\n    | y | ${L} |\n`, selected(7, L, "plain words")],
    [`x[^1]\n\n[^1]: First note.\n\n    | H | I |\n    | - | - |\n    | y | ${L} |\n`, selected(7, L, "plain words")],
  ]) {
    const placed = await planNewThread(source, selection, THREAD);
    console.log("edits" in placed ? JSON.stringify(applyTextEdits(source, placed.edits).replace(/<!-- COMMENT:t_1:thread[\s\S]*?-->/u, "[T]")) : placed.refused, placed.exact);
  }
})();
