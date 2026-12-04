// Prints the text the production rule reads between the markers of the two results of one selection.
"use strict";
const path = require("node:path");
const lib = require("./r5-lib.cjs");

const highlighted = (html) => {
  const from = html.indexOf("data-okf-comment-start=\"t_1\"");
  const to = html.indexOf("data-okf-comment-end=\"t_1\"");
  if (from < 0 || to < from) return `from ${from} to ${to}`;
  return html.slice(html.indexOf(">", from) + 1, html.lastIndexOf("<", to)).replace(/<[^>]*>|\s+|↩︎?/gu, "");
};

(async () => {
  const { renderMyst } = require(path.join(process.cwd(), "out/src/core/render/mystRenderer.js"));
  const source = "Intro[^2].\n\n> > |---|---|\nalpha bravo\\\n<div>carol</div>\n\nAfter.\n\n[^2]: Note.\n";
  const page = await lib.T.head.frames.renderPage(source);
  const list = lib.words(page);
  const i = list.findIndex((x) => x.w === "|---|---|");
  const j = list.findIndex((x, n) => n >= i && x.w === "After.");
  const edge = lib.edges(page, list, i, j);
  for (const k of ["e315", "head"]) {
    const written = await lib.comment(k, source, edge);
    const full = written.split("{S}").join(lib.SM).split("{E}").join(lib.EM).replace("[T]", "");
    const { html } = await renderMyst(full);
    console.log(k, JSON.stringify(written), "\n ", JSON.stringify(highlighted(html)));
  }
})().catch((error) => { console.error(error); process.exit(1); });
