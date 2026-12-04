// Round 11, ruling O-108: selections in a later paragraph indented four spaces, as the page posts them.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });
const HEADS = { footnote: "Intro.\n\nx[^1]\n\n[^1]: First.\n\n    ", "definition list": "Intro.\n\nTerm\n: First.\n\n    " };
for (const [head, start] of Object.entries(HEADS)) {
  add(`o ${head}: image with text before`, `${start}See ![alt](a.png) now\n\nAfter words.\n`, t("See"), { img: 0, side: "after" });
  add(`o ${head}: image alone`, `${start}![alt](a.png) tail\n\nAfter words.\n`, { img: 0, side: "before" }, t("tail"));
  add(`o ${head}: bare url`, `${start}See https://example.com/x now\n\nAfter words.\n`, t("example"), t("example"));
  add(`o ${head}: autolink`, `${start}See <https://example.com/x> now\n\nAfter words.\n`, t("example"), t("example"));
  add(`o ${head}: plain words`, `${start}Second plain words here\n\nAfter words.\n`, t("plain"), t("here"));
  add(`o ${head}: first plain words`, `${start}Second plain words here\n\nAfter words.\n`, t("Second"), t("plain"));
}
module.exports = cases;
