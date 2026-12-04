// Prints the rendered comment attributes of the e315377 result of one selection in a footnote.
"use strict";
const path = require("node:path");
const lib = require("./r5-lib.cjs");

(async () => {
  const { renderMyst } = require(path.join(process.cwd(), "out/src/core/render/mystRenderer.js"));
  const source = "x[^2]\n\n[^2]: First note\n\n    -|\n\nAfter.\n";
  const page = await lib.T.head.frames.renderPage(source);
  const list = lib.words(page);
  const i = list.findIndex((x) => x.w === "note");
  const j = list.findIndex((x, n) => n >= i && x.w === "-|");
  const written = await lib.comment("e315", source, lib.edges(page, list, i, j));
  console.log(JSON.stringify(written));
  const full = written.split("{S}").join(lib.SM).split("{E}").join(lib.EM).replace("[T]", "");
  console.log((await renderMyst(full)).html);
})().catch((error) => { console.error(error); process.exit(1); });
