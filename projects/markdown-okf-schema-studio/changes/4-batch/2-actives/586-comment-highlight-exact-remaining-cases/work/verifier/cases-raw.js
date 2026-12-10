const IMG = '<img src="a.png" alt="alt text">';
const img = (from) => ({ from, img: true });
module.exports = [
  ["raw-to-img-note-blank", ":::{note}\nwords first\n\n<div>raw</div>\n\n" + IMG + "\n:::\n", img("raw"), ".admonition"],
  ["raw-to-img-note", ":::{note}\nwords first\n\n<div>raw</div>\n" + IMG + "\n:::\n", img("raw"), ".admonition"],
  ["raw-to-img-top", "words first\n\n<div>raw</div>\n\n" + IMG + "\n", img("raw")],
  ["raw-to-img-item-blank", "- words first\n\n  <div>raw</div>\n\n  " + IMG + "\n", img("raw")],
  ["last-letter-to-img-note", ":::{note}\nwords first\n\n" + IMG + "\n:::\n", img("t"), ".admonition"],
  ["linkdef-last-letter", ":::{note}\nwords first\n\n[l]: https://e.org\n" + IMG + "\n:::\n", img("t"), ".admonition"],
  ["img-note-two-word-fn", "x[^1]\n\n:::{note}\nwords first\n\n[^1]: first note\n" + IMG + "\n:::\n", { from: "first", nth: 1, img: true }, ".admonition"],
  ["img-top-two-word-fn", "x[^1]\n\n[^1]: first note\n" + IMG + "\n", { from: "note", nth: 1, img: true }],
  ["bold-dollars", "a $$x + y$$ now words\n", { word: "words" }],
  ["footnote-last-word-note", "x[^1]\n\n[^1]: The first note.\n", { word: "note", nth: 1 }],
];
