// Round 6, after the cut: the sources named by the limits of the doc, of REVIEW-226 and of the skill,
// placed from a page selection by the worktree and by f2fb635. "WIDE" is a marker pair on lines of
// their own around the block. Run from the worktree root.
"use strict";
const lib = require("./r6-lib.cjs");

const B = String.fromCharCode(92);
const math = (prefix, first = prefix) => `${first}alpha plain words here\n${prefix}$$\n${prefix}x = 1\n${prefix}$$\n`;
const FORMS = [
  ["math top", `Intro.\n\n${math("")}`, "plain", "words"],
  ["math quote", `Intro.\n\n${math("> ")}`, "plain", "words"],
  ["math note", `Intro.\n\n:::{note}\n${math("")}:::\n`, "plain", "words"],
  ["math warning", `Intro.\n\n:::{warning}\n${math("")}:::\n`, "plain", "words"],
  ["math dropdown", `Intro.\n\n:::{dropdown} T\n${math("")}:::\n`, "plain", "words"],
  ["math item first", `Intro.\n\n${math("  ", "- ")}`, "plain", "words"],
  ["math item second", `Intro.\n\n- first\n\n${math("  ")}`, "plain", "words"],
  ["math item in warning", `Intro.\n\n:::{warning}\n${math("  ", "- ")}:::\n`, "plain", "words"],
  ["plain warning", "Intro.\n\n:::{warning}\nalpha plain words here\n:::\n", "plain", "words"],
  ["math definition", "Intro.\n\nTerm\n: alpha plain words here\n  $$\n  x = 1\n  $$\n", "plain", "words"],
  ["loose wrapped item", "Intro.\n\n- see this\n  more words\n\n- other\n", "more", "words"],
  ["tight wrapped one", "Intro.\n\n- see this\n  more words\n", "more", "words"],
  ["tight wrapped quote", "Intro.\n\n> - see this\n>   more words\n", "more", "words"],
  ["tight wrapped note", "Intro.\n\n:::{note}\n- see this\n  more words\n:::\n", "more", "words"],
  ["tight one line", "Intro.\n\n- see this\n- more words\n", "more", "words"],
  ["pipeless top", "Intro.\n\nStep | Look\n--- | ---\nLogin | here now\n", "Login", "Login"],
  ["pipeless header", "Intro.\n\nStep | Look\n--- | ---\nLogin | here now\n", "Look", "Look"],
  ["pipeless note", "Intro.\n\n:::{note}\nStep | Look\n--- | ---\nLogin | here now\n:::\n", "here", "now"],
  ["pipeless table directive", "Intro.\n\n:::{table} T\nStep | Look\n--- | ---\nLogin | here now\n:::\n", "here", "now"],
  ["pipe table", "Intro.\n\n| Step | Look |\n| --- | --- |\n| Login | here now |\n", "here", "now"],
  ["pipe table note", "Intro.\n\n:::{note}\n| Step | Look |\n| --- | --- |\n| Login | here now |\n:::\n", "here", "now"],
  ["pipe table directive", "Intro.\n\n:::{table} T\n| Step | Look |\n| --- | --- |\n| Login | here now |\n:::\n", "here", "now"],
  ["pipe table quote", "Intro.\n\n> | Step | Look |\n> | --- | --- |\n> | Login | here now |\n", "here", "now"],
  ["pipe table alert", "Intro.\n\n> [!NOTE]\n> | Step | Look |\n> | --- | --- |\n> | Login | here now |\n", "here", "now"],
  ["pipe table item", "- lead\n\n  | Step | Look |\n  | --- | --- |\n  | Login | here now |\n", "here", "now"],
  ["backslash list", "- one" + B + "\n- two words\n", "two", "words"],
  ["backslash row other row", `Intro.\n\n:::{list-table}\n* - x\n  - y${B}\n* - two words\n  - z zed\n:::\n`, "zed", "zed"],
  ["backslash row same row", `Intro.\n\n:::{list-table}\n* - x here\n  - y${B}\n* - two\n  - z\n:::\n`, "here", "here"],
  ["backslash row last", `Intro.\n\n:::{list-table}\n* - first words\n  - second\n* - x\n  - y${B}\n:::\n`, "first", "words"],
  ["backslash row itself", `Intro.\n\n:::{list-table}\n* - x\n  - y${B}\n:::\n`, `y${B}`, `y${B}`],
  ["heading list line", "Intro.\n\n## Head\n- first item words\n- other\n", "first", "item"],
  ["heading list later", "Intro.\n\n## Head\n- first item\n- other words\n", "other", "words"],
  ["target top", "Intro.\n\n(tgt)=\nalpha plain words here\n", "alpha", "plain"],
  ["target footnote later", "x[^1]\n\n[^1]: First.\n\n    (tgt)=\n    alpha plain words\n", "alpha", "plain"],
  ["indented heading item", "1. item\n\n    ## Head title\n", "Head", "title"],
  ["quote final backslash", `> Some first words here.\n>\n> Then a path C:${B}\n`, "Then", `C:${B}`],
  ["backslash para end", `Intro.\n\nThen a path C:${B}\n`, "path", `C:${B}`],
  ["quote delimiter", "> alpha bravo\n> -|\n", "bravo", "bravo"],
  ["footnote one word", "x[^1] words.\n\n[^1]: The first note.\n", "first", "first"],
  ["footnote image", "Intro.\n\nx[^1]\n\n[^1]: see ![alt](a.png) now\n", "see", "now"],
  ["footnote url", "Intro.\n\nx[^1]\n\n[^1]: see https://e.org/x now\n", "see", "now"],
  ["footnote in quote", "> x[^1]\n>\n> [^1]: The first note.\n", "first", "note."],
  ["deflist first", "Term\n: The first words.\n", "first", "words."],
  ["deflist later", "Term\n: First.\n\n    Second plain words\n", "plain", "words"],
  ["deflist after later", "Term\n: First.\n\n    Second plain words\n\nAfter words here.\n", "After", "words"],
  ["footnote later first", "x[^1]\n\n[^1]: First.\n\n    Second plain words\n", "Second", "plain"],
];

(async () => {
  for (const [name, source, from, to] of FORMS) {
    const out = {};
    for (const k of ["base", "head"]) {
      const page = await lib.tree(k).frames.renderPage(source);
      const list = lib.words(page);
      const i = list.findIndex((word) => word.w === from);
      const j = list.findIndex((word, index) => index >= i && word.w === to);
      if (i < 0 || j < 0) { out[k] = `WORD NOT FOUND ${list.map((word) => word.w).join(",")}`; continue; }
      out[k] = await lib.comment(k, source, lib.edges(page, list, i, j));
    }
    const written = out.head;
    const wide = /(^|\n)[> \t]*\{S\}\n/u.test(written) && /\n[> \t]*\{E\}\n/u.test(written);
    console.log(name, "|", wide ? "WIDE" : "inline", "|", JSON.stringify(written.replace(/\n*\[T\]\n?$/u, "")),
      out.base === written ? "" : `| base ${JSON.stringify(out.base)}`);
  }
})();
