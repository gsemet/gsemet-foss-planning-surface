// Round 9: selections that start or end in an image, an autolink or a bare URL.
// `from`/`to` are source substrings: the range goes from the start of `from` to the end of `to`.
"use strict";
const TABLE = (cell) => `Intro.\n\n| a | b |\n| --- | --- |\n| ${cell} | z |\n\nAfter.\n`;
const IMG = "![alt text](a.png)";
const AUTO = "<https://example.com/x>";
const BARE = "https://example.com/x";
const forms = { image: [IMG, "text](a.png)", "![alt", "alt"], auto: [AUTO, "example.com/x>", "<https", "example"], bare: [BARE, "example.com/x", "https://exa", "example"] };
const cases = [];
for (const [kind, [whole, tail, head, mid]] of Object.entries(forms)) {
  const places = {
    "cell mid": TABLE(`x ${whole} y`),
    "cell first": TABLE(`${whole} y`),
    "para mid": `Intro.\n\nSee ${whole} now.\n`,
    "para first": `Intro.\n\n${whole} now.\n`,
    "doc first": `${whole} now.\n`,
    "item first": `- one\n- ${whole} now\n`,
    "item mid": `- one\n- see ${whole} now\n`,
    "note": `Intro.\n\n:::{note}\nSee ${whole} now.\n:::\n`,
    "heading": `## See ${whole} now\n`,
  };
  for (const [where, source] of Object.entries(places)) {
    cases.push({ name: `${kind} ${where} end-inside`, source, from: source.includes("See ") ? "See" : source.includes("see ") ? "see" : source.includes("x ") && kind === "image" ? "x " : whole, to: mid });
    cases.push({ name: `${kind} ${where} start-inside`, source, from: tail, to: source.includes(" now") ? "now" : "y" });
  }
  cases.push({ name: `${kind} only`, source: `Intro.\n\nSee ${whole} now.\n`, from: mid });
  cases.push({ name: `${kind} alone in paragraph`, source: `Intro.\n\n${whole}\n\nAfter.\n`, from: head, to: mid });
  cases.push({ name: `${kind} alone in item`, source: `- one\n- ${whole}\n`, from: mid });
  cases.push({ name: `${kind} alone in cell`, source: TABLE(whole), from: mid });
}
cases.push(
  { name: "linked image end", source: `Intro.\n\nSee [${IMG}](page.md) now.\n`, from: "See", to: "alt" },
  { name: "linked image start", source: `Intro.\n\nSee [${IMG}](page.md) now.\n`, from: "text", to: "now" },
  { name: "linked image in cell", source: TABLE(`x [${IMG}](https://e.org/p) y`), from: "alt" },
  { name: "linked image first", source: `Intro.\n\n[${IMG}](page.md)\n\nAfter.\n`, from: "alt" },
  { name: "image title", source: `See ![alt text](a.png "T (x)") now.\n`, from: "See", to: "alt" },
  { name: "image parens url", source: `See ![alt text](a_(1).png) now.\n`, from: "See", to: "alt" },
  { name: "image nested brackets", source: `See ![alt [two] text](a.png) now.\n`, from: "See", to: "two" },
  { name: "image reference", source: `See ![alt text][pic] now.\n\n[pic]: a.png\n`, from: "See", to: "alt" },
  { name: "image shortcut", source: `See ![pic] now.\n\n[pic]: a.png\n`, from: "See", to: "![pic" },
  { name: "image collapsed", source: `See ![pic][] now.\n\n[pic]: a.png\n`, from: "See", to: "![pic" },
  { name: "image wrapped alt", source: `See ![alt\ntext](a.png) now.\n`, from: "See", to: "alt" },
  { name: "email autolink", source: `Write <ada@example.com> now.\n`, from: "Write", to: "ada" },
  { name: "www bare", source: `See www.example.com/x now.\n`, from: "See", to: "example" },
  { name: "bare trailing dot", source: `See https://example.com/x.\n`, from: "See", to: "example" },
  { name: "bare in parens", source: `See (https://example.com/x) now.\n`, from: "See", to: "example" },
  { name: "bare in link text", source: `See [go https://example.com/x](page.md) now.\n`, from: "See", to: "example" },
  { name: "html img", source: `See <img src="a.png" alt="alt text"> now.\n`, from: "See", to: "alt" },
  { name: "html img block", source: `Intro.\n\n<img src="a.png" alt="alt text">\n\nAfter.\n`, from: "alt" },
  { name: "html img in cell", source: TABLE(`x <img src="a.png" alt="alt text"> y`), from: "x ", to: "alt" },
  { name: "diagram image lone", source: `Intro.\n\n![alt text](d.mmd)\n\nAfter.\n`, from: "alt" },
  { name: "diagram image in sentence", source: `Intro.\n\nSee ![alt text](d.mmd) now.\n`, from: "See", to: "alt" },
  { name: "two images", source: `Intro.\n\n![one](a.png) ![two](b.png)\n`, from: "one", to: "two" },
  { name: "figure-like image attrs", source: `Intro.\n\n![alt text](a.png){width=50%}\n\nAfter.\n`, from: "alt" },
  { name: "image in emphasis", source: `Intro.\n\nSee *![alt text](a.png)* now.\n`, from: "See", to: "alt" },
);
module.exports = cases;
