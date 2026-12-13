// The cases the request lists, one row each: [name, source, how, height scope].
const IMG = '<img src="a.png" alt="alt text">';
const FN = "x[^1]\n\n";
const DL = "Term\n: First.\n\n";
const cases = [
  ["later-footnote-para", FN + "[^1]: First.\n\n    Second plain words here\n", { word: "plain" }],
  ["later-footnote-img", FN + "[^1]: First.\n\n    See ![alt](a.png) now\n", { word: "See" }],
  ["later-footnote-url", FN + "[^1]: First.\n\n    See https://example.com/x now\n", { word: "now" }],
  ["later-footnote-heading", FN + "[^1]: First.\n\n    ## Head title\n", { word: "title" }],
  ["later-deflist-para", DL + "    Second plain words here\n", { word: "plain" }],
  ["later-deflist-heading", DL + "    ## Head title\n", { word: "title" }],
  ["later-footnote-table", FN + "[^1]: First.\n\n    | cell words | y |\n    | --- | --- |\n    | a | b |\n", { word: "words" }],
  ["footnote-second-word", FN + "[^1]: The first note.\n", { word: "first" }],
  ["footnote-last-word", FN + "[^1]: The first note.\n", { word: "note", nth: 1 }],
  ["footnote-from-first-char", FN + "[^1]: The first note.\n", { word: "The" }],
  ["footnote-in-quote", "> x[^1]\n>\n> [^1]: The first note.\n", { word: "first" }],
  ["footnote-in-alert", "x[^1]\n\n> [!NOTE]\n> body\n>\n> [^1]: The first note.\n", { word: "first" }],
  ["tight-item-top", "- first words here\n  and second line\n- two\n", { word: "second" }],
  ["tight-item-quote", "> - first words here\n>   and second line\n> - two\n", { word: "second" }],
  ["tight-item-first-line", "- first words here\n  and second line\n- two\n", { word: "words" }],
  ["bare-table", "Alpha | Beta\n--- | ---\none | two\n", { word: "two" }],
  ["quote-table", "> | alpha | bravo |\n> | --- | --- |\n> | one | two |\n", { word: "two" }],
  ["alert-table", "> [!NOTE]\n> | alpha | bravo |\n> | --- | --- |\n> | one | two |\n", { word: "two" }],
  ["alert-table-header", "> [!NOTE]\n> | alpha | bravo |\n> | --- | --- |\n> | one | two |\n", { word: "bravo" }],
  ["math-top", "plain words\n$$\nx = 1\n$$\n", { word: "words" }],
  ["math-quote", "> plain words\n> $$\n> x = 1\n> $$\n", { word: "words" }],
  ["math-note", ":::{note}\nplain words\n$$\nx = 1\n$$\n:::\n", { word: "words" }],
  ["math-warning", ":::{warning}\nplain words\n$$\nx = 1\n$$\n:::\n", { word: "words" }],
  ["math-dropdown", ":::{dropdown} Title\n:open:\nplain words\n$$\nx = 1\n$$\n:::\n", { word: "words" }],
  ["math-deflist", "Term\n: plain words\n  $$\n  x = 1\n  $$\n", { word: "words" }],
  ["math-loose-list", "- plain words\n  $$\n  x = 1\n  $$\n\n- two\n", { word: "words" }],
  ["math-item-second-para", "- one\n\n  plain words\n  $$\n  x = 1\n  $$\n", { word: "words" }],
  ["math-tight-first", "- words\n  $$\n  x = 1\n  $$\n", { word: "words" }],
  ["indented-heading", "1. item\n\n    ## Head title\n", { word: "title" }],
  ["list-table-backslash", ":::{list-table}\n* - plain words\n  - y\\\n:::\n", { word: "words" }],
  ["list-table-backslash-dash", "```{list-table}\n- - plain words\n  - y\\\n```\n", { word: "words" }],
  ["target-in-item", "- one\n\n  (tgt)=\n  alpha words\n", { word: "words" }],
  ["bs-before-raw-para", "some plain words here\\\n<div>raw</div>\n", { word: "plain" }],
  ["bs-before-raw-heading", "## some plain words here\\\n<div>raw</div>\n", { word: "plain" }],
  ["bs-before-raw-item", "- some plain words here\\\n<div>raw</div>\n", { word: "plain" }],
  ["bs-end-of-doc", "some plain words here\\\n", { word: "plain" }],
  ["older-token-footnote", FN + "[^1]: Word.\n", { word: "Word" }],
  ["older-tag-line", '<img src="a.png">\ncaption words\n', { word: "words" }],
  ["older-raw-html", "<div>hello world</div>\n", { word: "world" }],
  ["older-listtable-note", "::::{note}\n:::{list-table}\n* - plain words\n  - y\n:::\n::::\n", { word: "words" }],
  ["older-html-table", "<table>\n<tr><td>cell words</td></tr>\n</table>\n", { word: "words" }],
  ["older-glued-url", "See ab_https://example.com/x now\n", { word: "https://example.com/x" }],
  ["older-after-backslash", "- one\\\n- two words\n", { word: "two" }],
  ["older-backtick-note", "```{note}\nSee <img src=\"a.png\"> now words\n```\n", { word: "words" }],
  ["also-url-in-link-text", "[https://e.org/path/page docs](b.md)\n", { word: "path" }],
  ["also-shortcut-ref", "see [https://e.org/x] now\n\n[https://e.org/x]: https://e.org/y\n", { word: "e.org" }],
];
const around = [
  ["html-comment-above", (img) => `<!-- c -->\n${img}`],
  ["math-above", (img) => `$$\nx = 1\n$$\n${img}`],
  ["linkdef-2line-above", (img) => `[l]:\nb.md\n${img}`],
  ["linkdef-title-below-above", (img) => `[l]: b.md\n"title"\n${img}`],
  ["linkdef-2line-after", (img) => `${img}\n\n[l]:\nb.md`],
  ["footdef-2line-above", (img) => `[^1]: first\n    second\n\n${img}`],
  ["footdef-2line-right-above", (img) => `[^1]: first\n    second\n${img}`],
  ["footdef-2line-after", (img) => `${img}\n\n[^1]: first\n    second`],
  ["index-after", (img) => `${img}\n\n\`\`\`{index} term\n\`\`\``],
  ["plain", (img) => img],
];
const containers = [
  ["note", (b) => `:::{note}\nwords first\n\n${b}\n:::\n\nAfter.\n`, ".admonition"],
  ["alert", (b) => `> [!NOTE]\n> words first\n>\n${b.split("\n").map((l) => (l ? "> " + l : ">")).join("\n")}\n\nAfter.\n`, ".markdown-alert, .admonition"],
];
for (const [cname, wrap, scope] of containers) {
  for (const [aname, make] of around) {
    cases.push([`img-${cname}-${aname}`, "x[^1]\n\n" + wrap(make(IMG)), { from: "words first", img: true }, scope]);
  }
}
for (const [cname, source, scope] of [
  ["warning", `:::{warning}\nwords first\n\n<!-- c -->\n${IMG}\n:::\n\nAfter.\n`, ".admonition"],
  ["dropdown", `:::{dropdown} T\n:open:\nwords first\n\n<!-- c -->\n${IMG}\n:::\n\nAfter.\n`, "details"],
  ["admonition", `:::{admonition} T\nwords first\n\n<!-- c -->\n${IMG}\n:::\n\nAfter.\n`, ".admonition"],
  ["tab", `::::{tab-set}\n:::{tab-item} A\nwords first\n\n<!-- c -->\n${IMG}\n:::\n::::\n\nAfter.\n`, ".sd-tab-set, .myst-tab-set"],
  ["card-body", `:::{card} T\nwords first\n\n<!-- c -->\n${IMG}\n:::\n\nAfter.\n`, ".sd-card, .myst-card"],
  ["card-header", `:::{card}\nwords first\n\n<!-- c -->\n${IMG}\n^^^\nbody\n:::\n\nAfter.\n`, ".sd-card, .myst-card"],
]) cases.push([`img-${cname}-comment-above`, source, { from: "words first", img: true }, scope]);
cases.push(["img-only-note", `:::{note}\n${IMG}\n:::\n\nAfter.\n`, { img: true }, ".admonition"]);
cases.push(["img-only-alert", `> [!NOTE]\n> ${IMG}\n\nAfter.\n`, { img: true }, ".markdown-alert, .admonition"]);
module.exports = cases;
