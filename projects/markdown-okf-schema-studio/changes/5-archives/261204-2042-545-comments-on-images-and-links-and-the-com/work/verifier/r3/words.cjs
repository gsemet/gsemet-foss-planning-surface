// CR-545 Verifier, third pass: the round 8 wording (limits named in the doc, the skill and REVIEW-226).
"use strict";
const forms = [];
const add = (name, source, from, to) => forms.push({ name, source, from, to });
const at = (t, o) => ({ t, o });

// A table in a later indented part of a footnote or definition list.
add("t-footnote-table", "x[^1]\n\n[^1]: First.\n\n    | A | B |\n    | - | - |\n    | cell words | y |\n\nAfter.\n",
  at("cell words", 0), at("cell words", 10));
add("t-deflist-table", "Term\n: First.\n\n    | A | B |\n    | - | - |\n    | cell words | y |\n\nAfter.\n",
  at("cell words", 0), at("cell words", 10));
// A paragraph, heading or list item whose last line ends in a literal backslash.
add("b-para-html", "Intro.\n\nsome plain words here\\\n<div>raw</div>\n\nAfter.\n", at("plain words", 0), at("plain words", 11));
add("b-para", "Intro.\n\nsome plain words here\\\n\nAfter.\n", at("plain words", 0), at("plain words", 11));
add("b-para-earlier-line", "Intro.\n\nsome plain words\nlast line\\\n\nAfter.\n", at("plain words", 0), at("plain words", 11));
add("b-heading", "Intro.\n\n## some plain words here\\\n\nAfter.\n", at("plain words", 0), at("plain words", 11));
add("b-item", "Intro.\n\n- first item\n- some plain words here\\\n\nAfter.\n", at("plain words", 0), at("plain words", 11));
add("b-cell-control", "Intro.\n\n| A |\n| - |\n| some plain words |\n\nAfter.\n", at("plain words", 0), at("plain words", 11));
add("b-para-control", "Intro.\n\nsome plain words here\n\nAfter.\n", at("plain words", 0), at("plain words", 11));
// Bracketed words after `!` with no reference (the skill's example).
add("k-bracket", "Really![citation needed] ok then.\n", at("citation needed", 0), at("citation needed", 15));
// "a note or an alert with more content after it".
add("m-alert-more", "Intro.\n\n> [!NOTE]\n> words first\n>\n> <img src=\"a.png\" alt=\"alt\">\n>\n> more\n\nAfter.\n",
  at("words first", 0), { img: 0, side: "after" });
module.exports = forms;
