// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file>
// Selections made by the page (range) that start or end on an image with words under its tag line.
const root = process.cwd().replace(/\\/g, "/");
const { planNewThread } = require(`${root}/out/src/core/comments/inFilePlacement.js`);
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const { applyTextEdits } = require(`${root}/out/src/core/edits/textEdit.js`);
const P = require(`${root}/out/src/core/mapping/rawCopyKinds.js`).RAW_COPY_PLACEHOLDER;

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "A", createdAt: "2026-12-04T10:00:00.000Z", body: "x" }] };
const IMG = '<img src="a.png" alt="alt">';
const edge = (line, endLine, text, offset) => ({ line, endLine, text, offset });
const sel = (a, b) => ({ kind: "range", start: edge(...a), end: edge(...b) });
const TOP = `Intro.\n\n${IMG}\ncaption words\n\nAfter.\n`;
const QUOTE = `Intro.\n\n> ${IMG}\n> caption words\n\nAfter.\n`;
const CASES = {
  topEndOnImg: [TOP, sel([1, 1, "Intro.", 0], [3, 4, `${P}\ncaption words`, 1])],
  topStartOnImg: [TOP, sel([3, 4, `${P}\ncaption words`, 0], [6, 6, "After.", 5])],
  quoteEndOnImg: [QUOTE, sel([1, 1, "Intro.", 0], [3, 4, `${P}\ncaption words`, 1])],
  quoteStartOnImg: [QUOTE, sel([3, 4, `${P}\ncaption words`, 0], [6, 6, "After.", 5])],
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
