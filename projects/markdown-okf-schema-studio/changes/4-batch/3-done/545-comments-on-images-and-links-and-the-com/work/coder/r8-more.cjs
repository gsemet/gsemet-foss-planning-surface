// Round 8: what else can follow or precede an own-block `<img>` in a directive without showing anything,
// and the card separators. Same input format as r8-cases.cjs.
"use strict";
const forms = [];
const H = '<img src="a.png" alt="alt">';
const W = { t: "words first", o: 0 };
const end = { img: 0, side: "after" };
const add = (name, body, from = W, to = end) => forms.push({ name, source: `Intro.\n\n${body}\n\nAfter.\n`, from, to });
const note = (inner) => `:::{note}\n${inner}\n:::`;
const last = `words first\n\n${H}`;
add("m-percent", note(`${last}\n\n% a comment`));
add("m-html-comment", note(`${last}\n\n<!-- hidden -->`));
add("m-target", note(`${last}\n\n(tgt)=`));
add("m-target-above", note(`words first\n\n(tgt)=\n${H}`));
add("m-percent-above", note(`words first\n\n% a comment\n${H}`));
add("m-heading-above", `::::{card}\nwords first\n\n### Title\n${H}\n::::`);
add("m-option-above", `:::{note}\n:class: tip\n${H}\n:::`, { t: "Intro.", o: 0 });
add("m-card-header-words", `:::{card}\n${last}\n^^^\nBody words\n:::`);
add("m-alert-then-more", `> [!NOTE]\n> words first\n>\n> ${H}\n>\n> more words`);
add("m-alert-img-only", `> [!TIP]\n> ${H}`, { t: "Intro.", o: 0 });
module.exports = forms;
