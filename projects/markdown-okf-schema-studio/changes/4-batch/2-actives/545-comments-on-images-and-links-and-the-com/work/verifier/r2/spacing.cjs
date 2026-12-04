// An <img> block of its own at the end of containers whose last child loses its bottom margin, and, for
// comparison on main, other threads that end last in a note.
"use strict";
const forms = [];
const add = (name, source, from, to, more) => forms.push({ name, source, from, to, ...more });
const end = { img: 0, side: "after" };
const H = '<img src="a.png" alt="alt">';
add("sp-note", `Intro.\n\n:::{note}\nwords first\n\n${H}\n:::\n\nAfter.\n`, { t: "words first", o: 0 }, end);
add("sp-warning-img-only", `Intro.\n\n:::{warning}\n${H}\n:::\n\nAfter.\n`, { t: "Intro.", o: 0 }, end);
add("sp-dropdown", `Intro.\n\n:::{dropdown} Open\n:open:\nwords first\n\n${H}\n:::\n\nAfter.\n`, { t: "words first", o: 0 }, end);
add("sp-tab", `Intro.\n\n::::{tab-set}\n:::{tab-item} One\nwords first\n\n${H}\n:::\n::::\n\nAfter.\n`, { t: "words first", o: 0 }, end);
add("sp-card", `Intro.\n\n:::{card}\nwords first\n\n${H}\n:::\n\nAfter.\n`, { t: "words first", o: 0 }, end);
add("sp-quote-in-note", `Intro.\n\n:::{note}\nwords first\n\n> ${H}\n:::\n\nAfter.\n`, { t: "words first", o: 0 }, end);
add("sp-main-note-table", "Intro.\n\n:::{note}\nwords first\n\n| H | I |\n| - | - |\n| y | cell words |\n:::\n\nAfter.\n", { t: "words first", o: 0 }, { t: "cell words", o: 10 });
add("sp-main-note-quote", "Intro.\n\n:::{note}\nwords first\n\n> quoted words\n:::\n\nAfter.\n", { t: "words first", o: 0 }, { t: "quoted words", o: 12 });
add("sp-main-note-heading", "Intro.\n\n:::{note}\nwords first\n\n- item a\n\n  second part\n:::\n\nAfter.\n", { t: "words first", o: 0 }, { t: "second part", o: 11 });
module.exports = forms;
