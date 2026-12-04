// CR-545 Verifier, third pass: the round 8 fallback for an <img> block that ends a container.
// f- fixed forms, x- exact controls, w- forms the PR body names as worse, c- other neighbours.
"use strict";
const forms = [];
const H = '<img src="a.png" alt="alt">';
const end = { img: 0, side: "after" };
const doc = (block) => `Intro.\n\n${block}\n\nAfter.\n`;
const add = (name, block, from = "words first") => forms.push({ name, source: doc(block), from: { t: from, o: 0 }, to: end });
const note = (body) => `:::{note}\nwords first\n\n${body}\n:::`;

add("f-note", note(H));
add("f-note-img-only", `:::{note}\n${H}\n:::`, "Intro.");
add("f-alert-img-only", `> [!NOTE]\n> ${H}`, "Intro.");
add("f-alert", `> [!NOTE]\n> words first\n>\n> ${H}`);
add("f-warning", `:::{warning}\nwords first\n\n${H}\n:::`);
add("f-dropdown", `:::{dropdown} Open\n:open:\nwords first\n\n${H}\n:::`);
add("f-tab", `::::{tab-set}\n:::{tab-item} One\nwords first\n\n${H}\n:::\n::::`);
add("f-card", `:::{card}\nwords first\n\n${H}\n:::`);
add("f-card-header", `:::{card}\nwords first\n\n${H}\n^^^\nBody\n:::`);
add("f-grid-item", `::::{grid}\n:::{grid-item}\nwords first\n\n${H}\n:::\n::::`);

add("x-note-more", note(`${H}\n\nmore`));
add("x-quote-in-note", note(`> ${H}`));
add("x-list-in-note", `:::{note}\n- words first\n\n  ${H}\n:::`);
add("x-list-top", `- words first\n\n  ${H}\n\n- next`);
add("x-top", `words first\n\n${H}`);

add("w-comment-above", note(`<!-- c -->\n${H}`));
add("w-math-above", note(`$$\na = b\n$$\n${H}`));
add("w-linkdef-two-above", note(`[l]:\nb.md\n${H}`));
add("w-linkdef-title-after", note(`${H}\n\n[l]: b.md\n"title"`));
add("w-footnote-two-after", `:::{note}\nwords first[^1]\n\n${H}\n\n[^1]: first\n    second\n:::`);

add("c-comment-after", note(`${H}\n\n<!-- c -->`));
add("c-comment-after-noblank", note(`${H}\n<!-- c -->`));
add("c-comment-after-alert", `> [!NOTE]\n> words first\n>\n> ${H}\n>\n> <!-- c -->`);
add("c-comment-after-card", `:::{card}\nwords first\n\n${H}\n\n<!-- c -->\n:::`);
add("c-comment-above-blank", note(`<!-- c -->\n\n${H}`));
add("c-percent-after", note(`${H}\n\n% hidden`));
add("c-target-after", note(`${H}\n\n(tgt)=`));
add("c-index-after", `::::{note}\nwords first\n\n${H}\n\n:::{index} term\n:::\n::::`);
add("c-blockbreak-after", note(`${H}\n\n+++`));
module.exports = forms;
