// Round 8: `%` comment lines around an own-block image, selected by script (a drag gives no composer there).
"use strict";
const H = '<img src="a.png" alt="alt">';
const forms = [];
const add = (name, inner) => forms.push({ name, source: `Intro.\n\n:::{note}\n${inner}\n:::\n\nAfter.\n`, from: { t: "words first", o: 0 }, to: { img: 0, side: "after" }, prog: true });
add("p-percent-after", `words first\n\n${H}\n\n% a comment`);
add("p-percent-after-tight", `words first\n\n${H}\n% a comment`);
add("p-percent-above", `words first\n\n% a comment\n${H}`);
module.exports = forms;
