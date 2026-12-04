// Round 6, after the cut: the forms listed as left to fix, placed from a page selection (first word
// to last word) and copied, by the worktree and by f2fb635. Run from the worktree root.
"use strict";
const lib = require("./r6-lib.cjs");

const B = String.fromCharCode(92);
const FORMS = [
  ["x[^1]\n\n[^1]: First.\n\n    Second plain words here\n", "plain", "words"],
  ["Term\n: First.\n\n    Second plain words here\n", "plain", "words"],
  ["x[^1]\n\n[^1]: First.\n\n    ## Head title\n", "Head", "title"],
  ["x[^1]\n\n[^1]: First.\n\n    See https://example.com/x now\n", "See", "now"],
  ["Term\n: First.\n\n    See ![alt](a.png) now\n", "See", "now"],
  ["Intro.\n\n- see this\n  more words\n- other\n", "more", "words"],
  [`:::{list-table}\n* - x\n  - y${B}\n* - two words\n  - z zed\n:::\n`, "two", "words"],
  ["Intro.\n\n> | a | b |\n> |---|---|\n> | one two | z |\n", "one", "two"],
  ["Intro.\n\nStep | Look\n--- | ---\nLogin | here now\n", "here", "now"],
  ["1. item\n\n    ## Head title\n", "Head", "title"],
  ["x[^1] words.\n\n[^1]: The first note.\n", "first", "note."],
  ["x[^1] words.\n\n[^1]: The first note.\n", "first", "first"],
  ["Intro.\n\n> | Step | Look |\n> | --- | --- |\n> | Login | here now |\n", "here", "here"],
  ["Intro.\n\n- see this\n  more words\n- other\n", "see", "see"],
  ["Intro.\n\n```{note}\nsee ![alt](a.png) now\n```\n", "see", "now"],
  [":::{list-table}\n* - y\\\n* - two words\n:::\n", "words", "words"],
  ["- one\\\n- two words\n", "two", "words"],
  [":::{list-table}\n* - first words\n  - y\\\n:::\n", "first", "words"],
  ["Intro.\n\nStep | Look\n--- | ---\nLogin | here now\n", "Step", "Step"],
  ["Term\n: First words.\n", "First", "words."],
  ["Term\n: First text.\n\n      code line\n", "First", "text."],
  ["> alpha bravo\n> -|\n", "alpha", "alpha"],
  [`> Some first words here.\n>\n> Then a path C:${B}\n`, "words", `C:${B}`],
  ["Intro.\n\nalpha plain words here\n$$\nx = 1\n$$\n", "plain", "words"],
  ["- Alpha | Beta\n  --- | ---\n  cell | more\n", "cell", "cell"],
];

(async () => {
  for (const [source, from, to] of FORMS) {
    const out = {};
    for (const k of ["base", "head"]) {
      const page = await lib.tree(k).frames.renderPage(source);
      const list = lib.words(page);
      const i = list.findIndex((word) => word.w === from);
      const j = list.findIndex((word, index) => index >= i && word.w === to);
      if (i < 0 || j < 0) { out[k] = "WORD NOT FOUND"; continue; }
      const edge = lib.edges(page, list, i, j);
      out[k] = [await lib.comment(k, source, edge), lib.copy(k, source, edge)[0]];
    }
    console.log(JSON.stringify(source), `${from}..${to}`);
    console.log("  head", JSON.stringify(out.head));
    if (JSON.stringify(out.base) !== JSON.stringify(out.head)) console.log("  base", JSON.stringify(out.base));
    else console.log("  same as base");
  }
})();
