// Round 11, item 1: words under an <img> line (and under other tags that open a raw HTML block the
// line scanner does not know), in every container, as page selections.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const before = (img = 0) => ({ img, side: "before" });
const after = (img = 0) => ({ img, side: "after" });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });

const IMG = `<img src="a.png">`;
const FIRST = {
  img: IMG,
  IMG: `<IMG SRC="a.png">`,
  "wrapped img": `<img\nsrc="a.png">`,
  "br then img": `<br>\n<img src="a.png">`,
  "a img": `<a href="b.md">\n<img src="a.png">\n</a>`,
  "img then br": `<img src="a.png">\n<br>`,
  "span": `<span>`,
  "br": `<br>`,
};

/** `block` is the raw HTML block's lines; each container indents or prefixes them. */
const prefixed = (block, first, rest) => block.split("\n").map((line, i) => (i ? rest : first) + line).join("\n");
const CONTAINERS = {
  top: (b) => `Intro.\n\n${b}\n\nAfter.\n`,
  start: (b) => `${b}\n\nAfter.\n`,
  quote: (b) => `Intro.\n\n${prefixed(b, "> ", "> ")}\n\nAfter.\n`,
  loose: (b) => `Intro.\n\n${prefixed(b, "- ", "  ")}\n\n- two\n\nAfter.\n`,
  tight: (b) => `Intro.\n\n${prefixed(b, "- ", "  ")}\n- two\n\nAfter.\n`,
  continuation: (b) => `Intro.\n\n- one\n\n${prefixed(b, "  ", "  ")}\n\nAfter.\n`,
  note: (b) => `Intro.\n\n:::{note}\n${b}\n:::\n\nAfter.\n`,
  alert: (b) => `Intro.\n\n> [!NOTE]\n${prefixed(b, "> ", "> ")}\n\nAfter.\n`,
};

for (const [kind, opening] of Object.entries(FIRST)) {
  const block = `${opening}\ncaption words`;
  const containers = kind === "img" ? Object.keys(CONTAINERS) : ["top", "quote", "loose", "tight"];
  for (const where of containers) {
    const source = CONTAINERS[where](block);
    const name = `h ${kind} ${where}`;
    add(`${name}: one word`, source, t("caption"), t("caption"));
    add(`${name}: both words`, source, t("caption"), t("words"));
    add(`${name}: second word`, source, t("words"), t("words"));
    if (source.startsWith("Intro.")) add(`${name}: from the text before`, source, t("Intro."), t("caption"));
    add(`${name}: into the text after`, source, t("words"), t("After."));
    if (/<img/iu.test(opening)) {
      add(`${name}: from before the image to a word`, source, before(), t("caption"));
      add(`${name}: from the image into the text after`, source, before(), t("After."));
      if (source.startsWith("Intro.")) add(`${name}: from the text before to past the image`, source, t("Intro."), after());
    }
  }
}

// The same words where the block is a footnote or a definition, and quoted forms of those.
const OTHER = {
  footnote: `x[^1]\n\n[^1]: ${IMG}\n    caption words\n\nAfter.\n`,
  "quoted footnote": `> x[^1]\n>\n> [^1]: ${IMG}\n>     caption words\n\nAfter.\n`,
  "footnote span": `x[^1]\n\n[^1]: <span>\n    caption words\n\nAfter.\n`,
  "quoted footnote span": `> x[^1]\n>\n> [^1]: <span>\n>     caption words\n\nAfter.\n`,
  "definition list": `Term\n: ${IMG}\n  caption words\n\nAfter.\n`,
  "list in quote": `Intro.\n\n> - ${IMG}\n>   caption words\n> - two\n\nAfter.\n`,
  "list in note": `Intro.\n\n:::{note}\n- ${IMG}\n  caption words\n- two\n:::\n\nAfter.\n`,
  "h3 img": `Intro.\n\n<h3><img src="a.png"> caption words</h3>\n\nAfter.\n`,
  "h3 img in quote": `Intro.\n\n> <h3><img src="a.png"> caption words</h3>\n\nAfter.\n`,
  "h3 img in tight item": `Intro.\n\n- <h3><img src="a.png"> caption words</h3>\n- two\n\nAfter.\n`,
  "h3 no img in tight item, second line": `Intro.\n\n- <h3>\n  caption words</h3>\n- two\n\nAfter.\n`,
  "li img": `Intro.\n\n<li><img src="a.png">\ncaption words\n\nAfter.\n`,
  "comment line then img": `Intro.\n\n<!-- note -->\n${IMG}\ncaption words\n\nAfter.\n`,
  "text then img line (a paragraph)": `Intro.\n\nlead\n${IMG}\ncaption words\n\nAfter.\n`,
  "img and words on one line": `Intro.\n\n${IMG} caption words\n\nAfter.\n`,
  "img and words on one line, tight": `Intro.\n\n- ${IMG} caption words\n- two\n\nAfter.\n`,
};
for (const [kind, source] of Object.entries(OTHER)) {
  add(`o ${kind}: one word`, source, t("caption"), t("caption"));
  add(`o ${kind}: both words`, source, t("caption"), t("words"));
  add(`o ${kind}: into the text after`, source, t("words"), t("After."));
  if (source.startsWith("Intro.")) add(`o ${kind}: from the text before`, source, t("Intro."), t("caption"));
}
module.exports = cases;
