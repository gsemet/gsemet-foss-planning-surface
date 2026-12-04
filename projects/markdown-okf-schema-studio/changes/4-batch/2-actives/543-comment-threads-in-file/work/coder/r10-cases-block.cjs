// Round 10, forms of round 9 with no safe place, and the own-block <img> (inspector item 5), as page
// selections. An image alone has no Comment button, so each selection holds some text too.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const before = (img = 0) => ({ img, side: "before" });
const after = (img = 0) => ({ img, side: "after" });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });

const IMG = `<img src="a.png" alt="alt">`;
const OWN = {
  quote: `Intro.\n\n> ${IMG}\n\nAfter.\n`,
  note: `Intro.\n\n:::{note}\n${IMG}\n:::\n\nAfter.\n`,
  alert: `Intro.\n\n> [!NOTE]\n> ${IMG}\n\nAfter.\n`,
  "list continuation": `Intro.\n\n- one\n\n  ${IMG}\n\nAfter.\n`,
  "item then more": `Intro.\n\n- ${IMG}\n\n  more\n\nAfter.\n`,
  "item alone": `Intro.\n\n- one\n- ${IMG}\n\nAfter.\n`,
  "top level": `Intro.\n\n${IMG}\n\nAfter.\n`,
  "document start": `${IMG}\n\nAfter.\n`,
};
for (const [where, source] of Object.entries(OWN)) {
  if (source.includes("Intro.")) add(`5 ${where}: from the text before to past the image`, source, t(where.startsWith("list") ? "one" : "Intro."), after());
  if (source.includes("After.")) add(`5 ${where}: from before the image into the text after`, source, before(), t(where === "item then more" ? "more" : "After."));
  if (source.includes("Intro.") && source.includes("After.")) add(`5 ${where}: from the text before into the text after`, source, t("Intro."), t("After."));
}
add("5 quote with text after in the quote", `Intro.\n\n> ${IMG}\n>\n> text\n\nAfter.\n`, before(), t("text"));
add("5 note with text before in the note", `Intro.\n\n:::{note}\ntext\n\n${IMG}\n:::\n`, t("text"), after());
add("5 note with text after in the note", `Intro.\n\n:::{note}\n${IMG}\n\ntext\n:::\n`, before(), t("text"));
add("5 titled note", `Intro.\n\n:::{note} Look\n${IMG}\n:::\n\nAfter.\n`, t("Look"), after());

// Footnote definitions of one token (no safe place).
for (const [kind, body] of [["image", "![alt](a.png)"], ["linked image", "[![alt](a.png)](b.md)"], ["autolink", "<https://example.com/x>"],
  ["bare", "https://example.com/x"], ["img", IMG], ["image with space", "![alt text](a.png)"], ["see image", "see ![alt](a.png)"]]) {
  const source = `x[^1]\n\n[^1]: ${body}\n`;
  if (body.includes("example.com")) add(`footnote ${kind}`, source, t("example"), t("example"));
  else add(`footnote ${kind}`, source, t("x"), after());
}
module.exports = cases;
