// Round 11: <p align="center"> around <img> in a quote and in a note, as page selections.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });
const SOURCES = {
  quote: "> Intro text.\n>\n> <p align=\"center\">\n>   <img src=\"a.png\">\n> </p>\n>\n> Tail words.\n\nAfter words.\n",
  note: ":::{note}\nIntro text.\n\n<p align=\"center\">\n  <img src=\"a.png\">\n</p>\n\nTail words.\n:::\n\nAfter words.\n",
};
for (const [kind, source] of Object.entries(SOURCES)) {
  add(`p in a ${kind}: from the text before to past the image`, source, t("Intro"), t("Tail"));
  add(`p in a ${kind}: from the text before to the image`, source, t("Intro"), { img: 0, side: "after" });
}
module.exports = cases;
