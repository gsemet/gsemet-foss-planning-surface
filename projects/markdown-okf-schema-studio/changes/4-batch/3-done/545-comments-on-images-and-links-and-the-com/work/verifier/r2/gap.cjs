// Whether an end marker left as the last child of a note changes its spacing on main too, and the quote
// form of "Copy as Markdown" for a selection that starts at the first thing in a quote.
"use strict";
const forms = [];
const add = (name, source, from, to, more) => forms.push({ name, source, from, to, ...more });
const end = { img: 0, side: "after" };
const start = { img: 0, side: "before" };
add("gap-note-code", "Intro.\n\n:::{note}\nwords first\n\n```\ncode line here\n```\n:::\n\nAfter.\n", { t: "words first", o: 0 }, { t: "code line here", o: 14 });
add("gap-note-list", "Intro.\n\n:::{note}\nwords first\n\n- item a\n- item b\n:::\n\nAfter.\n", { t: "words first", o: 0 }, { t: "item b", o: 6 });
add("gap-note-para", "Intro.\n\n:::{note}\nwords first\n\nwords second\n:::\n\nAfter.\n", { t: "words first", o: 0 }, { t: "words second", o: 12 });
add("gap-note-imgmd", "Intro.\n\n:::{note}\nwords first\n\n![alt](a.png)\n:::\n\nAfter.\n", { t: "words first", o: 0 }, end);
add("gap-note-img-only", "Intro.\n\n:::{note}\n<img src=\"a.png\" alt=\"alt\">\n:::\n\nAfter words.\n", start, { t: "After words", o: 5 });
add("gap-dropdown-img", "Intro.\n\n:::{dropdown} Open\n:open:\n<img src=\"a.png\" alt=\"alt\">\n:::\n\nAfter.\n", { t: "Intro.", o: 0 }, end);
// the quote form of the copy
add("q-words-then-after", "> quoted words here\n\nAfter words.\n", { t: "quoted words", o: 0 }, { t: "After words", o: 5 });
add("q-words-mid-then-after", "> quoted words here\n\nAfter words.\n", { t: "quoted words", o: 7 }, { t: "After words", o: 5 });
add("q-img-md-then-after", "> ![alt](a.png)\n\nAfter words.\n", start, { t: "After words", o: 5 });
add("q-img-inline-then-after", "> <img src=\"a.png\" alt=\"alt\"> tail\n\nAfter words.\n", start, { t: "After words", o: 5 });
add("q-img-block-then-after", "> <img src=\"a.png\" alt=\"alt\">\n\nAfter words.\n", start, { t: "After words", o: 5 });
add("q-img-block-then-quoted", "> <img src=\"a.png\" alt=\"alt\">\n>\n> After words.\n", start, { t: "After words", o: 5 });
module.exports = forms;
