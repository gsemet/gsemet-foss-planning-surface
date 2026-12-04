// Run from a compiled tree: node --import ./scripts/register-myst-patches.mjs <this file>
// Plans a comment from the first `from` to the end of the next `to` and prints the written source
// and what lies between the rendered markers.
const root = process.cwd().replace(/\\/g, "/");
const { planNewThread } = require(`${root}/out/src/core/comments/inFilePlacement.js`);
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const { applyTextEdits } = require(`${root}/out/src/core/edits/textEdit.js`);

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "A", createdAt: "2026-12-04T10:00:00.000Z", body: "x" }] };
const CASES = {
  titleParen: ["x[^1]\n\n[^1]: See (accessed today)\n", "accessed"],
  titleQuote: ["x[^1]\n\n[^1]: See \"accessed today\"\n", "accessed"],
  titleUrl: ["x[^1]\n\n[^1]: https://e.org/x (accessed today)\n", "accessed"],
  titleNextLine: ["x[^1]\n\n[^1]: See\n    (accessed today)\n", "accessed"],
  oneWord: ["x[^1]\n\n[^1]: Word.\n", "Word"],
  oneImage: ["x[^1]\n\n[^1]: ![alt](a.png)\n", "alt"],
  backslashItem: ["- one\\\n- two words\n", "two"],
  backslashRow: ["| A | B |\n| --- | --- |\n| x | y\\ |\n| two | z |\n", "two"],
  laterImage: ["x[^1]\n\n[^1]: First.\n\n    See ![alt](a.png) now\n", "alt", "now"],
  laterUrlDef: ["Term\n: First.\n\n    See https://example.com/x now\n", "example", "now"],
  laterImageAround: ["x[^1]\n\n[^1]: First.\n\n    So see ![alt](a.png) now\n", "see", "now"],
  laterFirstChar: ["x[^1]\n\n[^1]: First.\n\n    Second plain words here\n", "Second", "plain"],
  laterFirstCharDef: ["Term\n: First.\n\n    Second plain words here\n", "Second", "plain"],
  laterFirstCharTwoWords: ["x[^1]\n\n[^1]: The first.\n\n    Second plain words here\n", "Second", "plain"],
  laterFirstCharThird: ["x[^1]\n\n[^1]: First.\n\n    Second one.\n\n    Third plain words\n", "Third", "plain"],
  laterImageTwo: ["x[^1]\n\n[^1]: The first.\n\n    See ![alt](a.png) now\n", "alt", "now"],
  imgCaptionTop: ["Intro.\n\n<img src=\"a.png\">\ncaption words\n\nAfter.\n", "caption"],
  rawTag:["Intro.\n\n> <img src=\"a.png\">\n> caption words\n\nAfter.\n", "caption"],
  htmlTable: ["<table>\n<tr><td>cell words</td></tr>\n</table>\n", "words"],
};

(async () => {
  for (const [name, [source, from, to = from]] of Object.entries(CASES)) {
    const start = source.indexOf(from);
    const placed = await planNewThread(source, { kind: "offsets", start, end: source.indexOf(to, start) + to.length }, THREAD);
    if (placed.refused) {
      console.log(`${name}: REFUSED`);
      continue;
    }
    const after = applyTextEdits(source, placed.edits);
    const written = after.replace(/(\r?\n)<!-- COMMENT:t_1:thread[\s\S]*?-->(\r?\n)?/, "$1{thread}$2");
    const { html } = await renderMyst(after);
    const between = /data-okf-comment-start="t_1"[^>]*><\/\w+>([\s\S]*?)<(?:span|div)\b[^>]*data-okf-comment-end="t_1"/.exec(html)?.[1];
    console.log(`${name}: ${JSON.stringify(written.replace(/<!-- COMMENT:t_1:(start|end) -->/g, (_, side) => side === "start" ? "[[" : "]]"))}`);
    console.log(`    shows ${JSON.stringify(between?.replace(/<img[^>]*>/g, "{img}").replace(/<(?!\{)[^>]*>/g, ""))}`);
  }
})();
