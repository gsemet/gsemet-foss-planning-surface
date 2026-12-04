// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file> [name]
// Plans comments around an <img> that is a block of raw HTML of its own, prints the written source,
// what lies between the rendered markers, and whether Delete gives the original source back.
const root = process.cwd().replace(/\\/g, "/");
const { planNewThread } = require(`${root}/out/src/core/comments/inFilePlacement.js`);
const { readThreadSource } = require(`${root}/out/src/core/comments/inFileSource.js`);
const { planDelete } = require(`${root}/out/src/core/comments/inFileThreads.js`);
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const { applyTextEdits } = require(`${root}/out/src/core/edits/textEdit.js`);
const P = require(`${root}/out/src/core/mapping/rawCopyKinds.js`).RAW_COPY_PLACEHOLDER;

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "A", createdAt: "2026-12-04T10:00:00.000Z", body: "x" }] };
const IMG = '<img src="a.png" alt="alt">';
const edge = (line, text, offset) => ({ line, endLine: line, text, offset });
const sel = (a, b) => ({ kind: "range", start: edge(...a), end: edge(...b) });

// [source, selection]
const around = (line, text = "Before.", next = line + 2) => sel([line - 2, text, 0], [line, P, 1]);
const CASES = {
  quote: [`Before.\n\n> ${IMG}\n\nAfter.\n`, sel([1, "Before.", 0], [3, P, 1])],
  quoteOn: [`Before.\n\n> ${IMG}\n\nAfter.\n`, sel([3, P, 0], [5, "After.", 5])],
  quoteThenText: [`Before.\n\n> ${IMG}\n>\n> Quoted words.\n`, sel([1, "Before.", 0], [3, P, 1])],
  quoteWithin: [`> Lead words.\n>\n> ${IMG}\n`, sel([1, "Lead words.", 5], [3, P, 1])],
  nested: [`Before.\n\n> > ${IMG}\n\nAfter.\n`, sel([1, "Before.", 0], [3, P, 1])],
  note: [`Before.\n\n:::{note}\n${IMG}\n:::\n\nAfter.\n`, sel([1, "Before.", 0], [4, P, 1])],
  titled: [`Before.\n\n:::{admonition} Title\n${IMG}\n:::\n\nAfter.\n`, sel([1, "Before.", 0], [4, P, 1])],
  alert: [`Before.\n\n> [!NOTE]\n> ${IMG}\n\nAfter.\n`, sel([1, "Before.", 0], [4, P, 1])],
  loose: [`Before.\n\n- one\n\n- ${IMG}\n\n- three\n`, sel([3, "one", 0], [5, P, 1])],
  looseOn: [`Before.\n\n- one\n\n- ${IMG}\n\n- three\n`, sel([5, P, 0], [7, "three", 5])],
  continuation: [`- one\n\n  ${IMG}\n\nAfter.\n`, sel([1, "one", 0], [3, P, 1])],
  itemMore: [`- ${IMG}\n\n  more\n\nAfter.\n`, sel([1, P, 0], [3, "more", 4])],
  itemAlone: [`- one\n- ${IMG}\n- three\n`, sel([1, "one", 0], [2, P, 1])],
  quotedItem: [`Before.\n\n> - one\n>\n> - ${IMG}\n`, sel([3, "one", 0], [5, P, 1])],
  top: [`Intro.\n\n${IMG}\n\nAfter.\n`, sel([1, "Intro.", 0], [3, P, 1])],
  topOn: [`Intro.\n\n${IMG}\n\nAfter.\n`, sel([3, P, 0], [5, "After.", 5])],
  topLast: [`Intro.\n\n${IMG}\n`, sel([1, "Intro.", 0], [3, P, 1])],
  topFirst: [`${IMG}\n\nAfter.\n`, sel([1, P, 0], [3, "After.", 5])],
  topCrlf: [`Intro.\r\n\r\n${IMG}\r\n\r\nAfter.\r\n`, sel([1, "Intro.", 0], [3, P, 1])],
  quoteCrlf: [`Intro.\r\n\r\n> ${IMG}\r\n\r\nAfter.\r\n`, sel([1, "Intro.", 0], [3, P, 1])],
  indented: [`Intro.\n\n  ${IMG}\n\nAfter.\n`, sel([1, "Intro.", 0], [3, P, 1])],
  upper: [`Intro.\n\n> <IMG SRC="a.png">\n\nAfter.\n`, sel([1, "Intro.", 0], [3, P, 1])],
  wrapped: [`Intro.\n\n<img src="a.png"\n  alt="alt">\n\nAfter.\n`, sel([1, "Intro.", 0], [3, P, 1])],
  captionLine: [`Intro.\n\n> ${IMG}\n> caption words\n\nAfter.\n`, sel([1, "Intro.", 0], [3, P, 1])],
  captionTop: [`Intro.\n\n${IMG}\ncaption words\n\nAfter.\n`, sel([1, "Intro.", 0], [3, P, 1])],
  twoImgs: [`Intro.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, sel([1, "Intro.", 0], [3, P, 1])],
  quoteBoth: [`> ${IMG}\n`, sel([1, P, 0], [1, P, 1])],
  merge2: [`Intro.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, sel([5, P, 0], [7, "After.", 5])],
  merge2One: [`Intro.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, sel([3, P, 0], [3, P, 1])],
  merge2Second: [`Intro.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, sel([5, P, 0], [5, P, 1])],
  merge2Both: [`Intro.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, sel([3, P, 0], [5, P, 1])],
  merge3: [`Intro.\n\n${IMG}\n\n${IMG}\n\n${IMG}\n\nAfter.\n`, sel([5, P, 0], [5, P, 1])],
  mergeQuote: [`Intro.\n\n> ${IMG}\n>\n> ${IMG}\n\nAfter.\n`, sel([3, P, 0], [3, P, 1])],
  mergeNote: [`Intro.\n\n:::{note}\n${IMG}\n\n${IMG}\n:::\n`, sel([1, "Intro.", 0], [4, P, 1])],
  mergeSpan: [`<span>one</span>\n\n${IMG}\n\nAfter.\n`, sel([1, "one", 0], [1, "one", 3])],
  mergeSpanImg: [`<span>one</span>\n\n${IMG}\n\nAfter.\n`, sel([3, P, 0], [3, P, 1])],
  footLater: [`x[^1]\n\n[^1]: First.\n\n    ${IMG}\n`, sel([1, "x", 0], [5, P, 1])],
  afterFence: ["```\ncode\n```\n\n" + `> ${IMG}\n\nAfter.\n`, sel([5, P, 0], [7, "After.", 5])],
};

(async () => {
  const only = process.argv[2];
  for (const [name, [source, selection]] of Object.entries(CASES)) {
    if (only && !name.startsWith(only)) continue;
    const placed = await planNewThread(source, selection, THREAD);
    if (placed.refused) {
      console.log(`${name}: REFUSED exact=${placed.exact}`);
      continue;
    }
    const after = applyTextEdits(source, placed.edits);
    const written = after.replace(/(\r?\n)<!-- COMMENT:t_1:thread[\s\S]*?-->(\r?\n)?/, "$1{thread}$2");
    const { html } = await renderMyst(after);
    const between = /data-okf-comment-start="t_1"[^>]*><\/\w+>([\s\S]*?)<(?:span|div)\b[^>]*data-okf-comment-end="t_1"/.exec(html)?.[1];
    const { threads } = await readThreadSource(after);
    const back = applyTextEdits(after, planDelete(after, threads.find((thread) => thread.id === "t_1")));
    console.log(`${name}: exact=${placed.exact} delete=${back === source ? "ok" : "DIFF " + JSON.stringify(back)} ${JSON.stringify(written.replace(/<!-- COMMENT:t_1:(start|end) -->/g, (_, side) => side === "start" ? "[[" : "]]"))}`);
    console.log(`    shows ${JSON.stringify(between?.replace(/<img[^>]*>/g, "{img}").replace(/<(?!\{)[^>]*>/g, ""))}`);
  }
})();
