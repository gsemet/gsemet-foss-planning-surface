// The PR body's two samples and its Deliverables table rows, as written there.
"use strict";
const forms = [];
const add = (name, source, from, to, more) => forms.push({ name, source, from, to, ...more });
const end = { img: 0, side: "after" };
const start = { img: 0, side: "before" };
const intro = { t: "Intro.", o: 0 };
add("sample-cell", "Intro.\n\n| Step | Look |\n| --- | --- |\n| Weekly | see ![load graph](load.png) |\n", { t: "see", o: 0 }, end);
add("sample-url", "Read the notes at https://example.com/notes first.\n", { t: "the notes", o: 0 }, { t: "example.com/notes", o: 8 });
// row 1: an image, from before, from after, in item, note, cell; broken image shows its alternative text
const I = "![alt](a.png)";
for (const [k, source] of [["para", `Intro.\n\nsee ${I} now\n`], ["item", `Intro.\n\n- first\n- see ${I} now\n- last\n`],
  ["note", `Intro.\n\n:::{note}\nsee ${I} now\n:::\n`], ["cell", `Intro.\n\n| A | B |\n| --- | --- |\n| see ${I} now | x |\n`]]) {
  add(`r1-${k}-end`, source, { t: "see", o: 0 }, end);
  add(`r1-${k}-start`, source, start, { t: "now", o: 3 });
}
add("r1-broken-alt", "Intro.\n\nsee ![alternative words](missing.png) now\n", { t: "see", o: 0 }, { t: "now", o: 3 });
// row 2: angle, email autolink, bare, www: an end inside the address
for (const [k, written, shown] of [["angle", "<https://example.com>", "example.com"], ["email", "<ada@example.com>", "ada@example.com"],
  ["bare", "https://example.com/x", "example.com/x"], ["www", "www.example.com", "www.example.com"], ["bare-email", "ada@example.com", "ada@example.com"]]) {
  for (const [where, source] of [["para", `Intro.\n\nsee ${written} now\n`], ["item", `Intro.\n\n- first\n- see ${written} now\n- last\n`],
    ["cell", `Intro.\n\n| A | B |\n| --- | --- |\n| see ${written} now | x |\n`]]) {
    add(`r2-${k}-${where}-end`, source, { t: "see", o: 0 }, { t: shown, o: 4 }, { prog: k !== "bare" && k !== "www" });
    add(`r2-${k}-${where}-start`, source, { t: shown, o: 4 }, { t: "now", o: 3 }, { prog: k !== "bare" && k !== "www" });
  }
}
// row 3: inline <img>
const H = '<img src="a.png">';
for (const [k, source] of [["para", `Intro.\n\nsee ${H} now\n`], ["item", `Intro.\n\n- first\n- see ${H} now\n- last\n`],
  ["note", `Intro.\n\n:::{note}\nsee ${H} now\n:::\n`], ["cell", `Intro.\n\n| A | B |\n| --- | --- |\n| see ${H} now | x |\n`]]) {
  add(`r3-${k}-end`, source, { t: "see", o: 0 }, end);
  add(`r3-${k}-start`, source, start, { t: "now", o: 3 });
}
// row 4: an <img> that is an HTML block of its own
const OWN = '<img src="a.png" alt="alt">';
add("r4-quote", `Intro.\n\n> ${OWN}\n\nAfter.\n`, intro, end);
add("r4-quote-words", `> words first\n>\n> ${OWN}\n`, { t: "words first", o: 0 }, end);
add("r4-quote-from-image", `> ${OWN}\n\nAfter words.\n`, start, { t: "After words", o: 5 });
add("r4-note", `Intro.\n\n:::{note}\n${OWN}\n:::\n\nAfter.\n`, intro, end);
add("r4-note-words", `:::{note}\nwords first\n\n${OWN}\n:::\n`, { t: "words first", o: 0 }, end);
add("r4-list", `Intro.\n\n- first\n\n- ${OWN}\n\n- last\n`, { t: "first", o: 0 }, end);
add("r4-top", `Intro.\n\n${OWN}\n\nAfter.\n`, intro, end);
// row 5: <img> alone in a cell of a colon list-table
add("r5-lt", `Intro.\n\n:::{list-table}\n* - Step\n  - Look\n* - Weekly\n  - ${OWN}\n:::\n`, { t: "Weekly", o: 0 }, end);
add("r5-lt-start", `Intro.\n\n:::{list-table}\n* - Step\n  - Look\n* - ${OWN}\n  - Weekly words\n:::\n`, start, { t: "Weekly words", o: 6 });
// row 6: glued address
add("r6-underscore", "See ab_https://e.org/x now.\n", { t: "See ab_", o: 7 }, { t: "See ab_", o: 22 });
add("r6-word", "See abhttps://e.org/x now.\n", { t: "See abh", o: 6 }, { t: "See abh", o: 21 });
// the sentence under the table: a URL in the text of a link is words
add("linktext-words", "see [https://e.org/path docs](b.md) now\n", { t: "see", o: 0 }, { t: "https://e.org", o: 5 });
module.exports = forms;
