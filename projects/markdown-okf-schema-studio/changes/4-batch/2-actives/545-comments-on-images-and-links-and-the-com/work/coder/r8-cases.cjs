// Round 8: an `<img>` that is its own HTML block at the end of a directive, and the forms around it
// that must stay exact. Input of the Verifier's select2.cjs and pixels.cjs (real drag, layout boxes).
"use strict";
const forms = [];
const H = '<img src="a.png" alt="alt">';
const H2 = '<img src="a.png" alt="two">';
const W = { t: "words first", o: 0 };
const I = { t: "Intro.", o: 0 };
const end = { img: 0, side: "after" };
const add = (name, body, from = W, to = end) => forms.push({ name, source: `Intro.\n\n${body}\n\nAfter.\n`, from, to });
const note = (inner, fence = ":::") => `${fence}{note}\n${inner}\n${fence}`;
const last = `words first\n\n${H}`;

// Last content of a directive: widen as main.
add("w-note", note(last));
add("w-warning-img-only", `:::{warning}\n${H}\n:::`, I);
add("w-dropdown", `:::{dropdown} Open\n:open:\n${last}\n:::`);
add("w-tab", `::::{tab-set}\n:::{tab-item} One\n${last}\n:::\n::::`);
add("w-card", `:::{card}\n${last}\n:::`);
add("w-card-footer", `:::{card}\n${last}\n+++\nFoot words\n:::`);
add("w-card-header", `:::{card}\n${H}\n^^^\nBody words\n:::`, I);
add("w-card-footer-img", `:::{card}\nBody words\n+++\n${H}\n:::`, I);
add("w-grid-card", `::::{grid}\n:::{grid-item-card} Title\n${last}\n:::\n::::`);
add("w-grid-item", `::::{grid}\n:::{grid-item}\n${last}\n:::\n::::`);
add("w-admonition", `:::{admonition} Mine\n${last}\n:::`);
add("w-versionadded", `:::{versionadded} 1.0\n${last}\n:::`);
add("w-sidebar", `:::{sidebar} Side\n${last}\n:::`);
add("w-margin", `:::{margin}\n${last}\n:::`);
add("w-div", `:::{div}\n${last}\n:::`);
add("w-backtick-note", note(last, "```"));
add("w-backtick-dropdown", `\`\`\`{dropdown} Open\n:open:\n${last}\n\`\`\``);
add("w-nested-inner", `::::{note}\n:::{tip}\n${last}\n:::\n::::`);
add("w-nested-outer", `::::{note}\n:::{tip}\nwords first\n:::\n\n${H}\n::::`);
add("w-note-crlf", note(last));
forms[forms.length - 1].source = forms[forms.length - 1].source.replace(/\n/gu, "\r\n");
add("w-note-blank-before-close", note(`${last}\n`));
forms.push({ name: "w-unclosed", source: `Intro.\n\n:::{note}\n${last}\n`, from: W, to: end });
add("w-note-in-item", `- :::{note}\n  words first\n\n  ${H}\n  :::`);
add("w-note-in-quote", `> :::{note}\n> words first\n>\n> ${H}\n> :::`);
add("w-two-own-img", note(`words first\n\n${H}\n${H2}`), W, { img: 1, side: "after" });
add("w-then-comment", note(`${last}\n\n% a comment`));
add("w-then-definition", note(`${last}\n\n[r]: b.md`));

// Not the last content, not own-block, or not directly in the directive: stay exact.
add("x-more-words", note(`${last}\n\nmore words`));
add("x-then-nested", `::::{note}\n${last}\n\n:::{tip}\ninner words\n:::\n::::`);
add("x-then-directive-backtick", note(`${last}\n\n\`\`\`{tip}\ninner words\n\`\`\``));
add("x-quote-in-note", note(`words first\n\n> ${H}`));
add("x-item-in-note", note(`words first\n\n- ${H}`));
add("x-item-continuation", note(`words first\n\n- item\n\n  ${H}`));
add("x-list-table", `:::{list-table}\n* - words first\n  - ${H}\n:::`);
add("x-top", last);
add("x-quote-top", `> words first\n>\n> ${H}`);
add("x-inline-after-words", note(`words first\n${H}`));
add("x-inline-same-line", note(`words first ${H}`));
add("x-two-img-one-line", note(`words first\n\n${H}${H2}`), W, { img: 1, side: "after" });
add("x-markdown-image", note("words first\n\n![alt](a.png)"));
add("x-card-footer-follows-words", `:::{card}\n${H}\n\nmore words\n+++\nFoot\n:::`, I);
add("x-plus-in-note", note(`${last}\n\n+++\n\nmore words`));

// Looked at, outside the item: not a directive.
add("o-alert", `> [!NOTE]\n> words first\n>\n> ${H}`);
add("o-footnote", `Text[^1].\n\n[^1]: words first\n\n    ${H}`);
add("o-definition", `Term\n: words first\n\n  ${H}`);

// The start side: an own-block image that is the first content of a directive.
add("s-first-in-note", note(`${H}\n\nwords last`), { img: 0, side: "before" }, { t: "words last", o: 10 });
add("s-first-in-card", `:::{card}\n${H}\n\nwords last\n:::`, { img: 0, side: "before" }, { t: "words last", o: 10 });

module.exports = forms;
