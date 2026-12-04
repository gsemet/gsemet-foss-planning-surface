// Round 6, after the cut: page selections around a lone image in a backtick-fenced note, by the
// worktree and by f2fb635, with the markers a plain reader shows. Run from the worktree root.
"use strict";
const lib = require("./r6-lib.cjs");
const MarkdownIt = require(`${lib.WT}/node_modules/markdown-it`);

const FORMS = [
  ["Intro.\n\n```{note}\n![alt](a.png)\n\nafter words\n```\n", "after", "words"],
  ["Intro.\n\n```{note}\nbefore words\n\n![alt](a.png)\n```\n", "before", "words"],
  ["Intro.\n\n```{note}\n![alt](a.png)\nafter words\n```\n", "after", "words"],
  ["Intro.\n\n```{note}\n- ![alt](a.png)\n- after words\n```\n", "after", "words"],
  ["Intro.\n\n:::{note}\n![alt](a.png)\n\nafter words\n:::\n", "after", "words"],
];

const shown = (written) => {
  const full = written.split("{S}").join(lib.SM).split("{E}").join(lib.EM).replace("[T]", "");
  return (new MarkdownIt({ html: true }).render(full).match(/&lt;!-- COMMENT:/gu) ?? []).length;
};

(async () => {
  for (const [source, from, to] of FORMS) {
    for (const k of ["base", "head"]) {
      const page = await lib.tree(k).frames.renderPage(source);
      const list = lib.words(page);
      const i = list.findIndex((word) => word.w === from);
      const j = list.findIndex((word, index) => index >= i && word.w === to);
      const written = await lib.comment(k, source, lib.edges(page, list, i, j));
      console.log(k, "shown", shown(written), JSON.stringify(written.replace(/\n*\[T\]\n?$/u, "")));
    }
  }
})();
