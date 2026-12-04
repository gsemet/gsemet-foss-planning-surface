// "Copy as Markdown" around a link or a raw tag pair the selection ends inside: the head's results that
// differed from main's, and the same forms without an image, to see what main does there.
"use strict";
const forms = [];
const add = (name, source, from, to, more) => forms.push({ name, source, from, to, ...more });
const end = { img: 0, side: "after" };
const start = { img: 0, side: "before" };
const I = '<img src="a.png">';
add("link-words", "[docs](b.md) more words now\n", { t: "docs", o: 0 }, { t: "more words", o: 4 }, { prog: true });
add("link-words-end", "see [the docs](b.md) now\n", { t: "see", o: 0 }, { t: "the docs", o: 3 }, { prog: true });
add("html-a-words", 'see <a href="u.md">link words</a> now\n', { t: "see", o: 0 }, { t: "link words", o: 10 });
add("html-a-words-block", 'Intro.\n\n<a href="u.md">link words</a>\n\nAfter.\n', { t: "Intro.", o: 0 }, { t: "link words", o: 10 });
add("a-img-block-before", `Intro.\n\n<a href="u.md">${I}</a>\n\nAfter.\n`, { t: "Intro.", o: 0 }, end);
add("a-img-block-after", `Intro.\n\n<a href="u.md">${I}</a>\n\nAfter words.\n`, start, { t: "After words", o: 5 });
add("a-img-inline-end", `see <a href="u.md">${I}</a> now\n`, { t: "see", o: 0 }, end);
add("a-img-inline-start", `see <a href="u.md">${I}</a> now\n`, start, { t: "now", o: 3 });
add("p-img-block-before", `Intro.\n\n<p align="center">${I}</p>\n\nAfter.\n`, { t: "Intro.", o: 0 }, end);
add("md-linked-img-end", "see [![alt](a.png)](u.md) now\n", { t: "see", o: 0 }, end);
add("lt-across-no-img", ":::{list-table}\n* - first\n  - cell words\n* - other\n  - last\n:::\n", { t: "cell words", o: 0 }, { t: "other", o: 5 });
add("lt-across-md-img", ":::{list-table}\n* - ![x](a.png)\n  - cell words\n* - other\n  - ![x](a.png)\n:::\n", { t: "cell words", o: 0 }, { t: "other", o: 5 });
module.exports = forms;
