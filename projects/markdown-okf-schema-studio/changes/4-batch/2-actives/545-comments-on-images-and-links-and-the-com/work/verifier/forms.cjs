// The forms this change says it fixes, each with a real selection. {t,o} = character o of the first text
// node holding t; {img, side} = left or right edge of the i-th image.
"use strict";
const IMG = '<img src="a.png" alt="alt text">';
const c = (name, source, from, to) => ({ name, source, from, to });
const pipe = (cell) => `Intro.\n\n| Step | Look |\n| --- | --- |\n| Weekly | ${cell} |\n`;
const list = (item) => `Intro.\n\n- first\n- ${item}\n- last\n`;
const note = (body) => `Intro.\n\n:::{note}\n${body}\n:::\n\nAfter.\n`;

const forms = [];
// 1. image alternative text (the image itself)
const image = "see ![load graph](a.png) now";
for (const [where, source, scope] of [["para", `Intro.\n\n${image}\n`, "p"], ["cell", pipe(image), "td"], ["item", list(image), "li"],
  ["note", note(image), ".admonition p, aside p"]]) {
  forms.push(c(`image-end-${where}`, source, { t: "see ", o: 0 }, { img: 0, side: "after" }));
  forms.push(c(`image-start-${where}`, source, { img: 0, side: "before" }, { t: " now", o: 4 }));
}
// 2. URL forms: end inside the URL, and start inside the URL
const urls = [["angle", "<https://example.com/notes>"], ["bare", "https://example.com/notes"], ["www", "www.example.com/notes"],
  ["email", "<ada@example.com>"]];
for (const [kind, url] of urls) {
  const shown = url.replace(/[<>]/g, "");
  const text = `see ${url} now`;
  for (const [where, source] of [["para", `Intro.\n\n${text}\n`], ["cell", pipe(text)], ["item", list(text)], ["note", note(text)]]) {
    if (where !== "para" && kind !== "bare" && !(where === "cell" && kind === "angle")) continue;
    forms.push(c(`${kind}-end-${where}`, source, { t: "see ", o: 0 }, { t: shown, o: 6 }));
    forms.push(c(`${kind}-start-${where}`, source, { t: shown, o: 6 }, { t: " now", o: 4 }));
  }
}
// 3. inline <img>
const inline = `see ${IMG} now`;
for (const [where, source] of [["para", `Intro.\n\n${inline}\n`], ["cell", pipe(inline)], ["item", list(inline)], ["note", note(inline)]]) {
  forms.push(c(`inlineimg-end-${where}`, source, { t: "see ", o: 0 }, { img: 0, side: "after" }));
  forms.push(c(`inlineimg-start-${where}`, source, { img: 0, side: "before" }, { t: " now", o: 4 }));
}
// 4. <img> block of its own in a quote (and at top level, in a note, a loose list)
forms.push(c("ownimg-quote-start", `Intro.\n\n> ${IMG}\n\nAfter.\n`, { img: 0, side: "before" }, { t: "After.", o: 5 }));
forms.push(c("ownimg-quote-end", `Intro.\n\n> ${IMG}\n\nAfter.\n`, { t: "Intro.", o: 0 }, { img: 0, side: "after" }));
forms.push(c("ownimg-top-end", `Intro.\n\n${IMG}\n\nAfter.\n`, { t: "Intro.", o: 0 }, { img: 0, side: "after" }));
forms.push(c("ownimg-note-end", note(`First.\n\n${IMG}`), { t: "First.", o: 0 }, { img: 0, side: "after" }));
forms.push(c("ownimg-looselist-end", `Intro.\n\n- first\n\n- ${IMG}\n\n- last\n`, { t: "first", o: 0 }, { img: 0, side: "after" }));
// 5. <img> alone in a list-table cell
for (const [fence, close] of [[":::{list-table}", ":::"], ["```{list-table}", "```"]]) {
  const source = `Intro.\n\n${fence}\n* - words\n  - B\n* - D\n  - ${IMG}\n${close}\n\nAfter.\n`;
  const k = fence.startsWith(":") ? "colon" : "backtick";
  forms.push(c(`ltimg-end-${k}`, source, { t: "D", o: 0 }, { img: 0, side: "after" }));
  forms.push(c(`ltimg-start-${k}`, source, { img: 0, side: "before" }, { t: "After.", o: 5 }));
}
// 6. later indented paragraph and heading of a footnote and of a definition list
const fn = "x[^1]\n\n[^1]: First note.\n\n    Second plain words here\n";
const dl = "Term\n: First text.\n\n    Second plain words here\n";
for (const [k, source] of [["fn", fn], ["dl", dl]]) {
  forms.push(c(`later-words-${k}`, source, { t: "Second plain", o: 7 }, { t: "Second plain", o: 18 }));
  forms.push(c(`later-firstchar-${k}`, source, { t: "Second plain", o: 0 }, { t: "Second plain", o: 12 }));
}
forms.push(c("later-heading-fn", "x[^1]\n\n[^1]: First words.\n\n    ## Head title\n", { t: "Head title", o: 5 }, { t: "Head title", o: 10 }));
forms.push(c("later-heading-dl", "Term\n: First text.\n\n    ## Head title\n", { t: "Head title", o: 5 }, { t: "Head title", o: 10 }));
// 7. list-table with a row ending in a literal backslash
for (const [fence, close] of [[":::{list-table}", ":::"], ["```{list-table}", "```"]]) {
  const source = `Intro.\n\n${fence}\n* - x\n  - y\\\n* - two words\n  - z\n${close}\n`;
  const k = fence.startsWith(":") ? "colon" : "backtick";
  forms.push(c(`ltslash-words-${k}`, source, { t: "two words", o: 4 }, { t: "two words", o: 9 }));
}
// 8. glued address
forms.push(c("glued-underscore", "See ab_https://e.org/x now.\n", { t: "See ab_", o: 7 }, { t: "See ab_", o: 22 }));
forms.push(c("glued-word", "See abhttps://e.org/x now.\n", { t: "See abh", o: 6 }, { t: "See abh", o: 21 }));
// words in a pipe cell, a list item, a note
forms.push(c("words-cell", pipe("alpha beta gamma"), { t: "alpha beta", o: 6 }, { t: "alpha beta", o: 10 }));
forms.push(c("words-item", list("alpha beta gamma"), { t: "alpha beta", o: 6 }, { t: "alpha beta", o: 10 }));
forms.push(c("words-note", note("alpha beta gamma"), { t: "alpha beta", o: 6 }, { t: "alpha beta", o: 10 }));
// the PR body's two samples
forms.push(c("prbody-cell", "| Step | Look |\n| --- | --- |\n| Weekly | see ![load graph](a.png) |\n", { t: "see ", o: 0 }, { img: 0, side: "after" }));
forms.push(c("prbody-url", "Read the notes at https://example.com/notes first.\n", { t: "Read ", o: 5 }, { t: "https://example.com/notes", o: 25 }));
// other claims of the body and docs
forms.push(c("image-only", `Intro.\n\n![load graph](a.png)\n`, { img: 0, side: "before" }, { img: 0, side: "after" }));
forms.push(c("citation", "Really![citation needed] ok.\n", { t: "Really", o: 8 }, { t: "Really", o: 23 }));
forms.push(c("two-imgs", `Intro.\n\n${IMG}\n\n${IMG}\n`, { t: "Intro.", o: 0 }, { img: 1, side: "after" }));
forms.push(c("linked-image", list("[![load graph](a.png)](b.md) more"), { t: "first", o: 0 }, { img: 0, side: "after" }));
forms.push(c("tight-later-line", "Intro.\n\n- see this\n  more words\n- other\n", { t: "more words", o: 0 }, { t: "more words", o: 4 }));
forms.push(c("bare-table-in-quote", "Intro.\n\n> Step | Look\n> --- | ---\n> Login | here now\n", { t: "here now", o: 0 }, { t: "here now", o: 4 }));
module.exports = forms;
