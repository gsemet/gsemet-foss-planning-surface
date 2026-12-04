// Round 6, after the cut: whether f2fb635's inline end after an `<img>` written over two lines, in a
// backtick-fenced note, gives its page a marker element at all. Run from the worktree root.
"use strict";
const path = require("node:path");
const lib = require("./r6-lib.cjs");

const source = "Intro.\n\n```{note}\nFirst words here.\n\n<img src=\"a.png\"\nalt=\"alt\">\n```\n\nAfter.\n";

(async () => {
  for (const k of ["base", "head"]) {
    const t = lib.tree(k);
    const start = source.indexOf("First");
    const end = source.indexOf("alt=\"alt\">") + "alt=\"alt\">".length;
    const result = await t.place.planNewThread(source, { kind: "offsets", start, end }, lib.THREAD);
    const written = t.edit.applyTextEdits(source, result.edits);
    const { renderMyst } = require(path.join(lib.ROOTS[k], "src/core/render/mystRenderer.js"));
    const { html } = await renderMyst(written);
    console.log(k, "start element", html.includes("data-okf-comment-start=\"t_1\""), "end element", html.includes("data-okf-comment-end=\"t_1\""));
  }
  const inline = source.replace("Intro.", `Intro.${lib.SM}`).replace("alt=\"alt\">", `alt="alt">${lib.EM}`);
  for (const k of ["base", "head"]) {
    const { renderMyst } = require(path.join(lib.ROOTS[k], "src/core/render/mystRenderer.js"));
    console.log(k, JSON.stringify((await renderMyst(source)).html), JSON.stringify((await renderMyst(inline)).html));
  }
})();
