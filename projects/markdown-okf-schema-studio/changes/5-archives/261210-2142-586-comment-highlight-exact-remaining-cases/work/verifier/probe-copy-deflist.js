// node probe-copy-deflist.js <compiled root> <out dir>: "Copy as Markdown" in a definition list with `$$`,
// and in tight items under a heading, with balanceEdges off and on.
const path = require("node:path");
const [root, outName] = process.argv.slice(2);
const { copyRaw, renderPage } = require(path.resolve(root, outName, "test/core/mapping/rawCopyFrames.js"));
const MATH = "$$\n  x = 1\n  $$\n";
const CASES = [
  ["dl-math-first-def", "Term\n: plain words\n  " + MATH, "words"],
  ["dl-math-first-def-first-word", "Term\n: plain words\n  " + MATH, "plain"],
  ["dl-math-term", "Term\n: plain words\n  " + MATH, "Term"],
  ["dl-math-two-terms-first", "Alpha\n: plain words\n  " + MATH + "\nBeta\n: other things\n", "words"],
  ["dl-math-two-terms-second-def", "Alpha\n: plain words\n  " + MATH + "\nBeta\n: other things\n", "things"],
  ["dl-math-second-term-has-math", "Alpha\n: other things\n\nBeta\n: plain words\n  " + MATH, "words"],
  ["dl-math-second-term-has-math-other", "Alpha\n: other things\n\nBeta\n: plain words\n  " + MATH, "things"],
  ["dl-math-second-def", "Term\n: other things\n: plain words\n  " + MATH, "words"],
  ["dl-math-blank", "Term\n: plain words\n\n  " + MATH, "words"],
  ["dl-no-math", "Term\n: plain words\n", "words"],
  ["dl-math-in-note", ":::{note}\nTerm\n: plain words\n  " + MATH + ":::\n", "words"],
  ["dl-math-in-quote", "> Term\n> : plain words\n>   $$\n>   x = 1\n>   $$\n", "words"],
  ["heading-item-top", "- ## Title\n  plain words\n- two\n", "words"],
  ["heading-item-numbered", "1. ## Title\n   plain words\n", "words"],
  ["heading-item-setext", "- Title\n  ---\n  plain words\n", "words"],
  ["heading-item-nested", "- one\n  - ## Title\n    plain words\n", "words"],
  ["heading-item-quote", "> - ## Title\n>   plain words\n", "words"],
  ["heading-item-note", ":::{note}\n- ## Title\n  plain words\n:::\n", "words"],
];
(async () => {
  for (const [name, source, word] of CASES) {
    const page = await renderPage(source);
    const out = [];
    for (const balanceEdges of [false, true]) {
      try {
        out.push(JSON.stringify(copyRaw(page, { text: word }, { text: word, offset: "end" }, { balanceEdges })));
      } catch (error) {
        out.push("error: " + String(error).split("\n")[0]);
      }
    }
    console.log(`${name}: word=${word} off=${out[0]} on=${out[1]}`);
  }
})();
