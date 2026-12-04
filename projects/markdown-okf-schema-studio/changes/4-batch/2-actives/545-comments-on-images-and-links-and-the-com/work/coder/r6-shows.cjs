// Round 6, after the cut: what the page highlights for the widened footnote and definition-list
// placements, and the ends after a lone image in a backtick-fenced note. Run from the worktree root.
"use strict";
const lib = require("./r6-lib.cjs");

const FORMS = [
  ["x[^1] words.\n\n[^1]: The first note.\n", "first", "first"],
  ["x[^1] words.\n\n[^1]: The first note.\n\nAfter.\n", "first", "note."],
  ["> x[^1]\n>\n> [^1]: The first note.\n", "first", "note."],
  ["x[^1]\n\n[^1]: First.\n\n    Second plain words\n", "plain", "words"],
  ["Term\n: First.\n\n    Second plain words\n", "plain", "words"],
  ["Intro.\n\n```{note}\n![alt](a.png)\n\nafter words\n```\n", "after", "words"],
  ["Intro.\n\n```{note}\nbefore words\n\n![alt](a.png)\n```\n", "before", "words"],
];

(async () => {
  for (const [source, from, to] of FORMS) {
    const page = await lib.tree("head").frames.renderPage(source);
    const list = lib.words(page);
    const i = list.findIndex((word) => word.w === from);
    const j = list.findIndex((word, index) => index >= i && word.w === to);
    const written = await lib.comment("head", source, lib.edges(page, list, i, j));
    console.log(JSON.stringify(source), `${from}..${to}`, JSON.stringify(written.replace(/\n*\[T\]\n?$/u, "")),
      JSON.stringify(await lib.shows(written)));
  }
  // An end right after an image that is the whole line, in a backtick-fenced note.
  const source = "Intro.\n\n```{note}\nbefore words\n\n![alt](a.png)\n```\n";
  for (const k of ["base", "head"]) {
    const t = lib.tree(k);
    const result = await t.place.planNewThread(source,
      { kind: "offsets", start: source.indexOf("before"), end: source.indexOf("a.png)") + 6 }, lib.THREAD);
    console.log(k, JSON.stringify(t.edit.applyTextEdits(source, result.edits).split("<!-- COMMENT:t_1:thread")[0]));
  }
})();
