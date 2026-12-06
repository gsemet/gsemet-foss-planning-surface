// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file> [name]
// Plans a comment on words of later indented paragraphs and prints the written source and the
// text between the two rendered markers.
const root = process.cwd().replace(/\\/g, "/");
const { planNewThread } = require(`${root}/out/src/core/comments/inFilePlacement.js`);
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const { applyTextEdits } = require(`${root}/out/src/core/edits/textEdit.js`);

const P = require(`${root}/out/src/core/mapping/rawCopyKinds.js`).RAW_COPY_PLACEHOLDER;
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "A", createdAt: "2026-12-04T10:00:00.000Z", body: "x" }] };

// [source, [1-based start line, start text of that block, from word], [end line, end block text, to word]]
const F = "x[^1]\n\n[^1]: First.\n\n    Second plain words here\n";
const FW = "x[^1]\n\n[^1]: First words here.\n\n    Second plain words here\n    more words now\n\n    Third paragraph.\n";
const D = "Term\n: First.\n\n    Second plain words here\n";
const DM = "Term\n: First words.\n\n    Second plain words here\n    more words now\n\n    Third paragraph.\n\nOther\n: Def.\n";
const two = "Second plain words here\nmore words now";
const CASES = {
  foot: [F, "plain words"],
  footLast: [F, "here"],
  footFirst: [F, "Second"],
  footWhole: [F, "Second plain words here"],
  footWords: [FW, "plain words", 5, two],
  footSecondLine: [FW, "more words", 5, two],
  footAcross: [FW, "here\nmore", 5, two],
  footThird: [FW, "paragraph", 8, "Third paragraph."],
  footQuote: ["x[^1]\n\n> [^1]: First.\n>\n>     Second plain words here\n", "plain words"],
  footItem: ["- x[^1]\n\n  [^1]: First.\n\n      Second plain words here\n- two\n", "plain words"],
  footNote: [":::{note}\nx[^1]\n\n[^1]: First.\n\n    Second plain words here\n:::\n", "plain words", 6],
  footSix: ["x[^1]\n\n[^1]: First.\n\n      Second plain words here\n", "plain words"],
  footCrlf: [F.replace(/\n/g, "\r\n"), "plain words"],
  footCode: ["x[^1]\n\n[^1]: First.\n\n    Second `plain words` here\n", "words", 5, "Second plain words here", "plain "],
  footList: ["x[^1]\n\n[^1]: First.\n\n    - item words here\n", "words", 5, "item words here"],
  def: [D, "plain words", 4],
  defLast: [D, "here", 4],
  defFirst: [D, "Second", 4],
  defWhole: [D, "Second plain words here", 4],
  defWords: [DM, "plain words", 4, two],
  defSecondLine: [DM, "more words", 4, two],
  defAcross: [DM, "here\nmore", 4, two],
  defThird: [DM, "paragraph", 7, "Third paragraph."],
  defQuote: ["> Term\n> : First.\n>\n>     Second plain words here\n", "plain words", 4],
  defItem: ["- Term\n  : First.\n\n      Second plain words here\n- two\n", "plain words", 4],
  defNote: [":::{note}\nTerm\n: First.\n\n    Second plain words here\n:::\n", "plain words", 5],
  defCrlf: [D.replace(/\n/g, "\r\n"), "plain words", 4],
  defFive: ["Term\n: First.\n\n     Second plain words here\n", "plain words", 4],
  defCode: ["Term\n: First.\n\n    Second `plain words` here\n", "words", 4, "Second plain words here", "plain "],
  defList: ["Term\n: First.\n\n    - item words here\n", "words", 4, "item words here"],
  defBetween: ["Term\n: First.\n\n  Two spaces.\n\n    Four spaces here\n", "spaces", 6, "Four spaces here"],
  defGrid: ["::::{grid}\n:::{grid-item}\nTerm\n: First.\n\n    Second plain words here\n:::\n::::\n", "plain words", 6],
  footImgWords: ["x[^1]\n\n[^1]: First.\n\n    See ![alt](a.png) now\n", "See", 5, "See alt now"],
  footAfterImg: ["x[^1]\n\n[^1]: First.\n\n    See ![alt](a.png) now\n", "now", 5, `See ${P} now`],
  footAtImg: ["x[^1]\n\n[^1]: First.\n\n    See ![alt](a.png) now\n", `See ${P}`, 5, `See ${P} now`],
  footMidAtImg: ["x[^1]\n\n[^1]: First.\n\n    So see ![alt](a.png) now\n", `see ${P}`, 5, `So see ${P} now`],
  footAround: ["x[^1]\n\n[^1]: First.\n\n    So see ![alt](a.png) now\n", `see ${P} now`, 5, `So see ${P} now`],
  defMidAtImg: ["Term\n: First.\n\n    So see ![alt](a.png) now\n", `see ${P}`, 4, `So see ${P} now`],
  defUrlWords: ["Term\n: First.\n\n    See https://example.com/x now\n", "See", 4, "See https://example.com/x now"],
  defAtUrl: ["Term\n: First.\n\n    See https://example.com/x now\n", "See https://example.com/x", 4, "See https://example.com/x now"],
  acrossBlocks: ["Before text.\n\nTerm\n: First.\n\n    Second plain words here\n\nAfter text.\n", null],
};

(async () => {
  const only = process.argv[2];
  for (const [name, [source, words, line = 5, block = "Second plain words here"]] of Object.entries(CASES)) {
    if (only && !name.startsWith(only)) continue;
    let selection;
    if (words === null) {
      selection = { kind: "range", start: { line: 1, endLine: 1, text: "Before text.", offset: 7 }, end: { line: 6, endLine: 6, text: "Second plain words here", offset: 12 } };
    } else {
      const offset = block.indexOf(words);
      const endLine = line + block.split("\n").length - 1;
      selection = { kind: "range", start: { line, endLine, text: block, offset }, end: { line, endLine, text: block, offset: offset + words.length } };
    }
    const placed = await planNewThread(source, selection, THREAD);
    if (placed.refused) {
      console.log(`${name}: REFUSED exact=${placed.exact}`);
      continue;
    }
    const after = applyTextEdits(source, placed.edits);
    const written = after.slice(0, after.search(/(\r?\n)<!-- COMMENT:t_1:thread/));
    const { html } = await renderMyst(after);
    const between = /data-okf-comment-start="t_1"[^>]*><\/\w+>([\s\S]*?)<(?:span|div)\b[^>]*data-okf-comment-end="t_1"/.exec(html)?.[1];
    console.log(`${name}: exact=${placed.exact} ${JSON.stringify(written.replace(/<!-- COMMENT:t_1:(start|end) -->/g, (_, side) => side === "start" ? "[[" : "]]"))}`);
    console.log(`    shows ${JSON.stringify(between?.replace(/<[^>]*>/g, ""))}`);
  }
})();
