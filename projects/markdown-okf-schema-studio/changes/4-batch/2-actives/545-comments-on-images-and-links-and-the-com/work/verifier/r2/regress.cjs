// Targeted forms around what the change touches, each written by hand: no regression against main?
// {t,o} = character o of the first text node holding t; {img,side} = an edge of the i-th image.
"use strict";
const forms = [];
const add = (name, source, from, to, more) => forms.push({ name, source, from, to, ...more });
// words from the start of `a` to the end of `b`
const w = (name, source, a, b = a, more) => add(name, source, { t: a, o: 0 }, { t: b, o: b.length }, more);
const imgEnd = { img: 0, side: "after" };
const imgStart = { img: 0, side: "before" };

// --- images: odd syntaxes, words beside them (not on them)
for (const [k, image] of [
  ["title-paren", '![alt](a.png "a (b")'], ["title-quote", "![alt](a.png 'it) is')"], ["angle-dest", "![alt](<a.png>)"],
  ["escaped-paren", "![alt](a\\).png)"], ["code-alt", "![a `]` b](a.png)"], ["nested", "![a [b] c](a.png)"], ["math-alt", "![$x$ a](a.png)"],
  ["entity-alt", "![a &amp; b](a.png)"], ["title-two", '![alt](a.png\n"two")'], ["linked", '[![alt](a.png "t")](u.md "x)y")'],
]) {
  const source = `Intro.\n\nsee ${image} now then\n`;
  w(`img-${k}-words-after`, source, "now then");
  w(`img-${k}-words-before`, source, "see");
  add(`img-${k}-through`, source, { t: "see", o: 0 }, imgEnd);
}
w("bang-before-image", "Intro.\n\nReally!![alt](a.png) now then\n", "now then");
w("bang-literal-link", "Intro.\n\nWow\\![the docs](x.md) now then\n", "the docs", "now");
w("bang-literal-end", "Intro.\n\nWow! [the docs](x.md) now! then\n", "Wow!", "now!");
w("undefined-ref", "Intro.\n\nReally![citation needed] ok then.\n", "citation needed");
w("undefined-ref-all", "Intro.\n\nReally![citation needed] ok then.\n", "Really", "ok");
w("undefined-collapsed", "Intro.\n\nReally![citation needed][] ok then.\n", "ok then");
w("wiki-like", "Intro.\n\nsee ![[a page]] now then\n", "now then");
w("two-images", "Intro.\n\n![a](a.png) middle words ![b](b.png) end\n", "middle words");
w("code-image", "Intro.\n\nuse `![alt](a.png)` here now\n", "here now");
w("code-image-in", "Intro.\n\nuse `![alt](a.png)` here now\n", "alt", "here");
w("code-htmlimg", "Intro.\n\nuse `<img src=x>` here now\n", "here now");
w("code-htmlimg-in", "Intro.\n\nuse `<img src=x>` here now\n", "img", "here");
w("comment-image", "Intro.\n\nsee <!-- ![x](y.png) --> now words\n", "now words");
w("comment-htmlimg", "Intro.\n\nsee <!-- <img src=a> --> now words\n", "see", "words");
w("link-then-image", "Intro.\n\n[docs](b.md) ![x](a.png) now words\n", "now words");
add("link-then-image-through", "Intro.\n\n[docs](b.md) ![x](a.png) now words\n", { t: "docs", o: 0 }, imgEnd);
w("math-then-image", "Intro.\n\nval $a$ ![x](a.png) now words\n", "now words");
w("footnote-after-image", "Intro.\n\nsee ![x](a.png)[^1] now words\n\n[^1]: Note here.\n", "see", "words");
w("image-cell-pipe", "Intro.\n\n| A | B |\n| --- | --- |\n| ![a\\|b](a.png) | cell words |\n", "cell words");
w("image-heading", "## see ![alt](a.png) title words\n\nBody.\n", "title words");

// --- URLs
const U = "https://e.org/x";
w("code-url", `Intro.\n\nrun \`curl ${U} now\` and ${U} end\n`, "curl", "now");
w("code-url-words", `Intro.\n\nrun \`curl ${U} now\` and then end\n`, "and then");
w("link-dest-shown", `Intro.\n\n[docs](${U}) and ${U} end words\n`, "docs");
w("link-dest-shown-end", `Intro.\n\n[docs](${U}) and ${U} end words\n`, "end words");
w("link-title-url", `Intro.\n\n[a doc](b.md "${U}") see ${U} end\n`, "a doc", "see");
w("span-attr-url", `Intro.\n\n<span title="${U}">words here</span> and ${U} end\n`, "words here");
w("link-text-url", `Intro.\n\n[${U} docs](b.md) now words\n`, "docs", "now");
w("link-text-url-start", `Intro.\n\nsee [${U} docs](b.md) now\n`, "see", "https://e.org");
w("link-self", `Intro.\n\nsee [${U}](${U}) now words\n`, "see", "words");
w("reflink-url-text", `Intro.\n\n[see ${U}][r] now words\n\n[r]: b.md\n`, "see", "now");
w("shortcut-url", `Intro.\n\n[${U}] now words\n\n[${U}]: b.md\n`, "now words");
add("shortcut-url-in", `Intro.\n\ngo [${U}] now words\n\n[${U}]: b.md\n`, { t: "go", o: 0 }, { t: "e.org", o: 5 }, { prog: true });
for (const [k, text] of [["parens", "https://e.org/a_(b)"], ["trail", `(${U}).`], ["strong", `**${U}**`], ["strike", `~~${U}~~`],
  ["emph", `*see ${U}*`], ["dquote", `"${U}"`], ["underscore-after", `${U}_`], ["underscore-around", `_${U}_`],
  ["entity", "https://e.org/?a=1&amp;b=2"], ["backslash", "https://e.org/a\\_b"], ["br", `<br> ${U}`]]) {
  const source = `Intro.\n\nsee ${text} now words\n`;
  w(`url-${k}-words`, source, "now words");
  w(`url-${k}-through`, source, "see", "now");
}
w("url-prefix-two", "Intro.\n\nhttps://e.org/a and https://e.org/abc end words\n", "and", "end");
add("url-prefix-two-in", "Intro.\n\nhttps://e.org/a and https://e.org/abc end words\n", { t: "and", o: 0 }, { t: "e.org/abc", o: 7 });
w("url-heading", `## see ${U} title words\n\nBody.\n`, "title words");
w("url-cell", `Intro.\n\n| A | B |\n| --- | --- |\n| see ${U} | cell words |\n`, "cell words");
w("url-cell-pipe", "Intro.\n\n| A | B |\n| --- | --- |\n| https://e.org/a\\|b | cell words |\n", "cell words");
w("url-crlf", `Intro.\r\n\r\nsee ${U}\r\nnow words\r\n`, "now words");
w("url-wrapped-para", `Intro.\n\nsee ${U}\nnow words and\n${U} end\n`, "now words", "end");

// --- raw <img>
const H = '<img src="a.png">';
w("html-own-top-after", `Intro.\n\n${H}\n\nAfter words.\n`, "After words.");
w("html-own-top-before", `Intro words.\n\n${H}\n\nAfter.\n`, "Intro words.");
w("html-own-across", `Intro.\n\n${H}\n\nAfter words.\n`, "Intro.", "After");
w("html-own-quote-words", `> ${H}\n>\n> quote words here\n`, "quote words");
w("html-own-list-words", `- ${H}\n- item words here\n- last\n`, "item words");
w("html-item-two-paras", `- first words\n\n  ${H}\n\n- last words\n`, "first words");
w("html-item-two-paras-last", `- first words\n\n  ${H}\n\n- last words\n`, "last words");
w("html-item-img-caption", `- ${H} caption words\n- other\n`, "caption words");
w("html-item-two-tags", `- ${H}\n  ${H}\n- other words\n`, "other words");
w("html-alert-list", `> [!NOTE]\n> - ${H}\n> - item words here\n`, "item words");
w("html-alert-list-first", `> [!NOTE]\n> intro words\n>\n> - ${H} cap words\n> - other\n`, "cap words");
w("html-alert-para", `> [!NOTE]\n> see ${H} now words\n`, "now words");
w("html-trailing", `Intro.\n\n${H} trailing words\n\nAfter.\n`, "trailing words");
w("html-gt-attr", 'Intro.\n\n<img src="a.png" alt="a > b">\n\nAfter words.\n', "After words.");
add("html-p-center", `Intro.\n\n<p align="center">${H}</p>\n\nAfter.\n`, { t: "Intro.", o: 0 }, imgEnd);
add("html-a-wrap", `Intro.\n\n<a href="u.md">${H}</a>\n\nAfter.\n`, { t: "Intro.", o: 0 }, imgEnd);
w("html-kbd", `Intro.\n\n<kbd>x</kbd> ${H} now words\n`, "now words");
w("html-pipe-cell", `Intro.\n\n| A | B |\n| --- | --- |\n| ${H} | cell words |\n`, "cell words");
w("html-listtable", `:::{list-table}\n* - ${H}\n  - cell words\n* - other\n  - ${H}\n:::\n`, "cell words");
w("html-listtable-across", `:::{list-table}\n* - ${H}\n  - cell words\n* - other\n  - ${H}\n:::\n`, "cell words", "other");
w("html-div-block", `Intro.\n\n<div>\n${H}\n</div>\n\nAfter words.\n`, "After words.");
add("html-own-crlf", `Intro.\r\n\r\n> ${H}\r\n\r\nAfter.\r\n`, { t: "Intro.", o: 0 }, imgEnd);
add("html-own-list-end", `Intro.\n\n- first\n- ${H}\n- last\n`, { t: "first", o: 0 }, imgEnd);
add("html-own-list-start", `Intro.\n\n- first\n- ${H}\n- last words\n`, imgStart, { t: "last words", o: 4 });
add("html-own-nested", `Intro.\n\n- top\n  - ${H}\n`, { t: "top", o: 0 }, imgEnd);

// --- backtick-fenced directives: placement, and what a plain reader shows
const tick = (body, name = "note") => `Intro.\n\n\`\`\`{${name}}\n${body}\n\`\`\`\n`;
for (const [k, line] of [["url", `see ${U} now words`], ["angle", `see <${U}> now words`], ["image", "see ![x](a.png) now words"],
  ["htmlimg", `see ${H} now words`], ["label", "see ![label] now words"], ["parens", "see ![a](x_(1).png) now words"],
  ["nested", "see ![a [b] c](a.png) now words"], ["linkimg", "[docs](b.md) ![x](a.png) now words"], ["code", "see `![x](a.png)` now words"],
  ["www", "see www.example.com now words"], ["email", "see ada@example.com now words"], ["linktext", `see [${U} docs](b.md) now words`]]) {
  const tail = k === "label" ? "\n[label]: a.png\n" : "";
  w(`tick-${k}-words`, tick(line) + tail, "now words");
  w(`tick-${k}-through`, tick(line) + tail, k === "linkimg" ? "docs" : "see", "now");
}
add("tick-url-end", tick(`see ${U} now words`), { t: "see", o: 0 }, { t: "e.org/x", o: 7 });
add("tick-url-start", tick(`see ${U} now words`), { t: "e.org/x", o: 0 }, { t: "now words", o: 3 });
add("tick-image-end", tick("see ![x](a.png) now words"), { t: "see", o: 0 }, imgEnd);
add("tick-image-start", tick("see ![x](a.png) now words"), imgStart, { t: "now words", o: 3 });
add("tick-image-alone", tick("![x](a.png)"), { t: "Intro.", o: 0 }, imgEnd);
add("tick-image-line2", tick("one words\n![x](a.png)"), { t: "one words", o: 0 }, imgEnd);
add("tick-htmlimg-end", tick(`see ${H} now words`), { t: "see", o: 0 }, imgEnd);
add("tick-htmlimg-own", tick(H), { t: "Intro.", o: 0 }, imgEnd);
add("tick-htmlimg-item", tick(`- one\n- ${H}`), { t: "one", o: 0 }, imgEnd);
w("tick-lt-url", tick(`* - see ${U}\n  - cell words`, "list-table"), "see", "cell words");
w("tick-lt-words", tick(`* - ${H}\n  - cell words`, "list-table"), "cell words");
add("tick-lt-image", tick("* - words\n  - ![x](a.png)", "list-table"), { t: "words", o: 0 }, imgEnd);

// --- footnotes
const fn = (def) => `Intro words[^1].\n\nMiddle text.\n\n[^1]: ${def}\n`;
w("fn-words-url", fn(`see ${U} and more words`), "more words");
w("fn-words-image", fn("see ![x](a.png) and more words"), "more words");
w("fn-words-htmlimg", fn(`see ${H} and more words`), "more words");
w("fn-through-url", fn(`see ${U} and more words`), "see", "and");
add("fn-through-image", fn("see ![x](a.png) and more words"), { t: "see", o: 0 }, imgEnd);
w("fn-plain", fn("The first note."), "first note");
w("fn-onetoken-word", fn("Word."), "Word.");
w("fn-ref-in-para-url", `Intro.\n\nsee ${U}[^1] now words\n\n[^1]: Note.\n`, "now words");
w("fn-ref-through", `Intro.\n\nsee ${U}[^1] now words\n\n[^1]: Note.\n`, "see", "now");
w("fn-lazy", "para words\n[^1]: like this.\n", "para words");
w("fn-image-label", "x[^1]\n\n[^1]: First.\n\n    Second ![a](a.png) plain words\n", "plain words");

// --- quotes
const deeper = "Intro.\n\n> > deeper words\n> [^1]: like this.\n\nAfter.\n";
w("Q-deeper-first", deeper, "deeper");
w("Q-deeper-like", deeper, "like");
w("Q-deeper-both", deeper, "deeper words", "this.");
w("Q-deeper-lazy", "> > deeper words\n> lazy more words\n", "lazy more");
w("Q-deeper-url", `> > deeper ${U} words\n> lazy more words\n`, "lazy more");
w("Q-deeper-image", "> > deeper ![x](a.png) words\n> [^1]: like this.\n", "like");
w("Q-deeper-ref", "> > deeper words\n> [r]: like this\n", "deeper");
w("Q-url-lazy", `> first words\nlazy ${U} words here\n`, "words here");
w("Q-image-words", "> see ![x](a.png) quote words\n", "quote words");
w("Q-two-lines-url", `> see ${U}\n> quote words\n`, "quote words");
w("Q-wrapped-image", "> see ![load\n> graph](a.png) quote words\n", "quote words");
add("Q-wrapped-image-through", "> see ![load\n> graph](a.png) quote words\n", { t: "see", o: 0 }, imgEnd);
w("Q-list-wrapped-image", "- see ![load\n  graph](a.png) item words\n- other\n", "item words");
w("Q-table", `> | A | B |\n> | --- | --- |\n> | see ${U} | cell words |\n`, "cell words");
module.exports = forms;
