// Round 11, item 2: a block of raw HTML outside any quote, list or note, as page selections.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });
const BLOCKS = {
  div: "<div>hello world</div>",
  "div lines": "<div>\nhello world\n</div>",
  "p center img": "<p align=\"center\">\n  <img src=\"a.png\">\n</p>\n<p>hello world</p>",
  h3: "<h3>hello world</h3>",
  span: "<span>\nhello world",
};
for (const [kind, block] of Object.entries(BLOCKS)) {
  const source = `Intro text.\n\n${block}\n\nAfter words.\n`;
  add(`d ${kind}: in the block`, source, t("hello"), t("world"));
  add(`d ${kind}: from the block into the text after`, source, t("hello"), t("After"));
  add(`d ${kind}: from the text before into the block`, source, t("Intro"), t("hello"));
  add(`d ${kind}: over the block`, source, t("text"), t("After"));
}
module.exports = cases;
