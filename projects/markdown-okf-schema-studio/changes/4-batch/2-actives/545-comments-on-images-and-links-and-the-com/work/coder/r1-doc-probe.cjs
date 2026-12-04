// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file>
// Source texts the documentation names: what the page's selection writes and highlights.
const root = process.cwd().replace(/\\/g, "/");
const { planNewThread } = require(`${root}/out/src/core/comments/inFilePlacement.js`);
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const { applyTextEdits } = require(`${root}/out/src/core/edits/textEdit.js`);
const P = require(`${root}/out/src/core/mapping/rawCopyKinds.js`).RAW_COPY_PLACEHOLDER;

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "A", createdAt: "2026-12-04T10:00:00.000Z", body: "x" }] };
const edge = (line, text, offset) => ({ line, endLine: line, text, offset });
const sel = (a, b) => ({ kind: "range", start: edge(...a), end: edge(...b) });
const offsets = (source, from, to = from) => {
  const start = source.indexOf(from);
  return { kind: "offsets", start, end: source.indexOf(to, start) + to.length };
};
const DEF_IMG = 'Term\n: First.\n\n    <img src="a.png" alt="alt">\n';
const DEF_WORDS = 'Term\n: First.\n\n    <img src="a.png" alt="alt"> after words\n';
const DIV = "Intro.\n\n<div>hello world</div>\n\nAfter.\n";
const THIRD = "x[^1]\n\n[^1]: The first.\n\n    See https://example.com/x now\n";
const FIRST_IMG = '<img src="a.png" alt="alt">\n\nAfter.\n';
const TITLE = "x[^1]\n\n[^1]: See (today)\n\n    Second plain words here\n";
const CASES = {
  firstAfterTitle: [TITLE, offsets(TITLE, 'Second', 'plain')],
  defImg: [DEF_IMG, sel([4, P, 0], [4, P, 1])],
  defImgWords: [DEF_WORDS, offsets(DEF_WORDS, "after words")],
  divWords: [DIV, offsets(DIV, "world")],
  divAround: [DIV, offsets(DIV, "Intro", "After")],
  laterUrl: [THIRD, offsets(THIRD, "https://example.com/x")],
  firstImg: [FIRST_IMG, sel([1, P, 0], [1, P, 1])],
};

(async () => {
  for (const [name, [source, selection]] of Object.entries(CASES)) {
    const placed = await planNewThread(source, selection, THREAD);
    if (placed.refused) {
      console.log(`${name}: REFUSED`);
      continue;
    }
    const after = applyTextEdits(source, placed.edits);
    const written = after.replace(/(\r?\n)<!-- COMMENT:t_1:thread[\s\S]*?-->(\r?\n)?/, "$1{thread}$2");
    const { html } = await renderMyst(after);
    const between = /data-okf-comment-start="t_1"[^>]*><\/\w+>([\s\S]*?)<(?:span|div)\b[^>]*data-okf-comment-end="t_1"/.exec(html)?.[1];
    console.log(`${name}: exact=${placed.exact} ${JSON.stringify(written.replace(/<!-- COMMENT:t_1:(start|end) -->/g, (_, side) => side === "start" ? "[[" : "]]"))}`);
    console.log(`    shows ${JSON.stringify(between?.replace(/<img[^>]*>/g, "{img}").replace(/<(?!\{)[^>]*>/g, ""))}`);
  }
})();
