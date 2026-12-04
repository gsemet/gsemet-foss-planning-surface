// A sample of each limit that docs/user/review-comments.md "Known limits" and the PR body name, with the
// source text the doc quotes.
"use strict";
const c = (name, source, from, to) => ({ name, source, from, to });
const forms = [];
const ref = (def) => `Intro words[^1].\n\nMiddle text.\n\n${def}\n`;
const intro = { t: "Middle text.", o: 0 };
const fnImg = { img: 0, side: "after" };
// L1 one-token footnote definition: from the text before it to its end, and on it alone
for (const [k, body, end] of [
  ["img", "![alt](a.png)", fnImg], ["angle", "<https://example.com/x>", { t: "example.com/x", o: 13 }],
  ["bare", "https://example.com/x", { t: "example.com/x", o: 13 }], ["htmlimg", '<img src="a.png" alt="alt">', fnImg],
  ["word", "Word.", { t: "Word.", o: 5 }]]) {
  forms.push(c(`L1-${k}-from-intro`, ref(`[^1]: ${body}`), intro, end));
  const start = end.img !== undefined ? { t: "Middle text.", o: 0 } : { t: end.t, o: 0 };
  if (end.img === undefined) forms.push(c(`L1-${k}-alone`, ref(`[^1]: ${body}`), start, end));
}
// definitions and definition lines with no blank line are taken in
forms.push(c("L1-word-two-defs", "A[^1] B[^2].\n\nMiddle text.\n\n[^1]: Word.\n[^2]: Another note here.\n", { t: "Word.", o: 0 }, { t: "Word.", o: 4 }));
// L2 one token and a title
for (const [k, body, shown] of [["paren", "See (accessed today)", "accessed today"], ["quote", 'See "accessed today"', "accessed today"],
  ["url", "https://e.org/x (accessed today)", "accessed today"]]) {
  forms.push(c(`L2-${k}`, ref(`[^1]: ${body}`), { t: shown, o: 0 }, { t: shown, o: 8 }));
}
// L3 image, URL, img in a later paragraph
for (const [host, head, pre] of [["fn", "x[^1]\n\nMiddle text.\n\n", "[^1]: First."], ["dl", "Middle text.\n\nTerm\n", ": First."]]) {
  const later = (line) => `${head}${pre}\n\n    ${line}\n`;
  forms.push(c(`L3-${host}-img`, later("See ![alt](a.png) now"), { t: "See ", o: 0 }, fnImg));
  forms.push(c(`L3-${host}-url`, later("See https://example.com/x now"), { t: "See ", o: 0 }, { t: "example.com/x", o: 8 }));
  forms.push(c(`L3-${host}-url-startinside`, later("See https://example.com/x now"), { t: "example.com/x", o: 8 }, { t: " now", o: 4 }));
  forms.push(c(`L3-${host}-htmlimg`, later('<img src="a.png">'), { t: "First.", o: 0 }, fnImg));
  // a comment inside such a paragraph, on words that do not touch the image or URL
  forms.push(c(`L3-${host}-words-beside-url`, later("See https://example.com/x now please"), { t: " now please", o: 5 }, { t: " now please", o: 11 }));
  // L4 start at the first character of the later paragraph
  forms.push(c(`L4-${host}`, later("Second plain words here"), { t: "Second plain", o: 0 }, { t: "Second plain", o: 12 }));
}
forms.push(c("L4-fn-title", "x[^1]\n\nMiddle text.\n\n[^1]: See (today)\n\n    Second plain words here\n", { t: "Second plain", o: 0 }, { t: "Second plain", o: 12 }));
forms.push(c("L4-fn-twotoken", "x[^1]\n\nMiddle text.\n\n[^1]: First note.\n\n    Second plain words here\n", { t: "Second plain", o: 0 }, { t: "Second plain", o: 12 }));
// L5 words under a tag line, and the image of that line
forms.push(c("L5-caption", 'Intro.\n\n<img src="a.png">\ncaption words\n\nAfter.\n', { t: "caption words", o: 0 }, { t: "caption words", o: 7 }));
forms.push(c("L5-image", 'Intro.\n\n<img src="a.png">\ncaption words\n\nAfter.\n', { t: "Intro.", o: 0 }, fnImg));
// L6 raw HTML block
forms.push(c("L6-div-alone", "Intro.\n\n<div>hello world</div>\n\nAfter.\n", { t: "hello world", o: 0 }, { t: "hello world", o: 5 }));
forms.push(c("L6-div-from-before", "Intro.\n\n<div>hello world</div>\n\nAfter.\n", { t: "Intro.", o: 0 }, { t: "hello world", o: 5 }));
forms.push(c("L6-div-across", "Intro.\n\n<div>hello world</div>\n\nAfter.\n", { t: "Intro.", o: 0 }, { t: "After.", o: 5 }));
forms.push(c("L6-p-center-img", 'Intro.\n\n<p align="center">\n<img src="a.png">\n</p>\n\nAfter.\n', { t: "Intro.", o: 0 }, fnImg));
// L7 literal backslash at the end of a list-table row
forms.push(c("L7-backslash-row", "Intro.\n\n:::{list-table}\n* - x\n  - y\\\n* - two words\n  - z\n:::\n", { t: "Intro.", o: 0 }, { t: "y\\", o: 2 }));
forms.push(c("L7-backslash-item", "- one\\\n- two words\n", { t: "one\\", o: 0 }, { t: "one\\", o: 4 }));
// L8 list-table in containers
const lt = [":::{list-table}", "* - Step", "  - Look", "* - Login", "  - here now", ":::"];
const quote = (p) => lt.map((l) => p + l).join("\n");
const wrap = (open) => `Intro.\n\n::::{${open}\n${lt.join("\n")}\n::::\n`;
const sel = [{ t: "here now", o: 0 }, { t: "here now", o: 4 }];
for (const [k, open] of [["note", "note}"], ["seealso", "seealso}"], ["admonition", "admonition} T"], ["dropdown", "dropdown} T"],
  ["versionadded", "versionadded} 1.0"], ["versionchanged", "versionchanged} 1.0"], ["deprecated", "deprecated} 1.0"]]) {
  forms.push(c(`L8-${k}`, wrap(open), ...sel));
}
forms.push(c("L8-quote", `Intro.\n\n${quote("> ")}\n`, ...sel));
forms.push(c("L8-alert", `Intro.\n\n> [!NOTE]\n${quote("> ")}\n`, ...sel));
forms.push(c("L8-tabitem-in-note", `Intro.\n\n:::::{note}\n::::{tab-set}\n:::{tab-item} A\n${lt.join("\n").replace(/:::/g, "```")}\n:::\n::::\n:::::\n`, ...sel));
// Other limits
forms.push(c("O1-fn-firstchar", "x[^1]\n\nMiddle text.\n\n[^1]: First note words.\n", { t: "First note", o: 0 }, { t: "First note", o: 5 }));
forms.push(c("O2-after-backslash-item", "- one\\\n- two words\n", { t: "two words", o: 0 }, { t: "two words", o: 3 }));
forms.push(c("O2-after-backslash-row", ":::{list-table}\n* - x\n  - y\\\n* - two words\n  - z\n:::\n", { t: "two words", o: 0 }, { t: "two words", o: 3 }));
forms.push(c("O3-glued-underscore", "See ab_https://example.com/x now.\n", { t: "See ab_", o: 7 }, { t: "See ab_", o: 28 }));
forms.push(c("O3-glued-word", "See abhttps://example.com/x now.\n", { t: "See abh", o: 6 }, { t: "See abh", o: 27 }));
forms.push(c("O4-backtick-note", "Intro.\n\n```{note}\nalpha beta gamma\n```\n", { t: "alpha beta", o: 6 }, { t: "alpha beta", o: 10 }));
forms.push(c("O4-backtick-lt", `Intro.\n\n${lt.join("\n").replace(/:::/g, "```")}\n`, ...sel));
forms.push(c("O5-html-table", "Intro.\n\n<table><tr><td>alpha beta</td></tr></table>\n\nAfter.\n", { t: "alpha beta", o: 0 }, { t: "alpha beta", o: 5 }));
// the PR body's last limit: a footnote-like line that continues the paragraph of a deeper quote
forms.push(c("Q-deeper-quote", "Intro.\n\n> > deeper words\n> [^1]: like this.\n\nAfter.\n", { t: "like this.", o: 0 }, { t: "like this.", o: 4 }));
forms.push(c("Q-deeper-quote-first", "Intro.\n\n> > deeper words\n> [^1]: like this.\n\nAfter.\n", { t: "deeper words", o: 0 }, { t: "deeper words", o: 6 }));
// ends a drag cannot reach (inside links), by script
for (const [k, body] of [["angle", "<https://example.com/x>"], ["bare", "https://example.com/x"]]) {
  forms.push({ ...c(`P-L1-${k}-alone`, ref(`[^1]: ${body}`), { t: "example.com/x", o: 0 }, { t: "example.com/x", o: 13 }), prog: true });
}
forms.push({ ...c("P-L1-img-words-before", ref("[^1]: ![alt](a.png)"), { t: "Middle text.", o: 0 }, { t: "Footnotes", o: 9 }) });
forms.push({ ...c("P-L3-dl-htmlimg", `Middle text.

Term
: First.

    <img src="a.png">
`, { t: "Middle text.", o: 0 }, { t: "First.", o: 6 }), prog: true });
forms.push(c("P-fn-twotoken-img", ref("[^1]: see ![alt](a.png) here"), { t: "see ", o: 0 }, { img: 0, side: "after" }));
forms.push({ ...c("P-fn-twotoken-url", ref("[^1]: see https://example.com/x here"), { t: "see ", o: 0 }, { t: "example.com/x", o: 13 }) });
module.exports = forms;
