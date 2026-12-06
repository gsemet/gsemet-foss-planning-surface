// Round 11, item 3: footnote lines a plain CommonMark reader takes for a link reference definition
// with a title, as page selections.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });
const doc = (line) => `Intro.\n\nx[^1]\n\n[^1]: ${line}\n\nAfter words.\n`;
const LINES = {
  paren: "See (accessed today)",
  double: 'See "accessed today"',
  single: "See 'accessed today'",
  "url paren": "https://e.org/x (accessed today)",
  "autolink paren": "<https://e.org/x> (accessed today)",
  "code paren": "`code` (accessed today)",
  "image paren": "![alt](a.png) (accessed today)",
  "two lines of title": "See (accessed\n    today)",
  "title on the next line": "See\n    (accessed today)",
  "text after the title": "See (accessed today).",
  "two words before": "See this (accessed today)",
};
for (const [kind, line] of Object.entries(LINES)) {
  const source = doc(line);
  const head = /See|https|code/u.exec(line)?.[0] === "https" ? "e.org" : line.startsWith("`") ? "code" : "See";
  const first = kind === "image paren" ? { img: 0, side: "before" } : t(head);
  add(`ti ${kind}: first word`, source, first, kind === "image paren" ? { img: 0, side: "after" } : t(head));
  add(`ti ${kind}: first title word`, source, t("accessed"), t("accessed"));
  add(`ti ${kind}: title words`, source, t("accessed"), t("today"));
  add(`ti ${kind}: last title word`, source, t("today"), t("today"));
  add(`ti ${kind}: first word to title`, source, first, t("today"));
  add(`ti ${kind}: from the text before to the first word`, source, t("Intro."), kind === "image paren" ? { img: 0, side: "after" } : t(head));
  add(`ti ${kind}: from the text before into the title`, source, t("Intro."), t("accessed"));
  add(`ti ${kind}: title into the text after`, source, t("today"), t("After"));
}
// The same line in a quote, a note and a list item.
const WRAPPED = {
  quote: "> x[^1]\n>\n> [^1]: See (accessed today)\n\nAfter words.\n",
  note: ":::{note}\nx[^1]\n\n[^1]: See (accessed today)\n:::\n\nAfter words.\n",
  item: "- x[^1]\n\n  [^1]: See (accessed today)\n- two\n\nAfter words.\n",
};
for (const [kind, source] of Object.entries(WRAPPED)) {
  add(`ti in a ${kind}: first word`, source, t("See"), t("See"));
  add(`ti in a ${kind}: title words`, source, t("accessed"), t("today"));
  add(`ti in a ${kind}: first word to title`, source, t("See"), t("today"));
}
module.exports = cases;
