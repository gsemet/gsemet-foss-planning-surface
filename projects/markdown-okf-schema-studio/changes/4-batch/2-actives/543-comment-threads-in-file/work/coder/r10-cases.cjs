// Round 10 cases, as page selections. `t(text, n, at)`: the nth occurrence of rendered text (the
// selection starts at its start, or ends at its end, unless `at` gives an offset in it).
// `before(i)` / `after(i)`: a side of the i-th image of the page.
"use strict";
const t = (text, n, at) => ({ t: text, n, at });
const before = (img = 0) => ({ img, side: "before" });
const after = (img = 0) => ({ img, side: "after" });
const cases = [];
const add = (name, source, from, to) => cases.push({ name, source, from, to });

const TABLE = (cell) => `Intro.\n\n| a | b |\n| --- | --- |\n| ${cell} | z |\n\nAfter.\n`;
const CONTAINERS = {
  "cell mid": (w) => TABLE(`x ${w} y`),
  "cell first": (w) => TABLE(`${w} y`),
  "para mid": (w) => `Intro.\n\nSee ${w} now.\n`,
  "para first": (w) => `Intro.\n\n${w} now.\n`,
  "doc first": (w) => `${w} now.\n`,
  "item first": (w) => `- one\n- ${w} now\n`,
  "item mid": (w) => `- one\n- see ${w} now\n`,
  "note": (w) => `Intro.\n\n:::{note}\nSee ${w} now.\n:::\n`,
  "heading": (w) => `## See ${w} now\n`,
};
const IMG = "![alt text](a.png)";
const AUTO = "<https://example.com/x>";
const BARE = "https://example.com/x";

// Round 9's matrix, from the page: end inside (from the word before) and start inside (to the word after).
for (const [where, build] of Object.entries(CONTAINERS)) {
  const source = build(IMG);
  const head = source.includes("See ") ? "See" : source.includes("see ") ? "see" : source.includes("x !") ? "x" : undefined;
  const tail = source.includes(" now") ? "now" : "y";
  // The word before the image, or the previous block's text when the image opens its block.
  const lead = head ? t(head) : where === "cell first" ? t("b") : where === "item first" ? t("one") : where === "para first" ? t("Intro.") : undefined;
  if (lead) add(`image ${where} end`, source, lead, after());
  add(`image ${where} start`, source, before(), t(tail));
  for (const [kind, whole] of [["auto", AUTO], ["bare", BARE]]) {
    const text = build(whole);
    const url = "https://example.com/x";
    add(`${kind} ${where} end-inside`, text, head ? t(head) : t(url, 1, 0), t("https://example", 1));
    add(`${kind} ${where} start-inside`, text, t("example.com/x"), t(tail));
  }
}
for (const [kind, whole] of [["auto", AUTO], ["bare", BARE]]) {
  add(`${kind} only (part of url)`, `Intro.\n\nSee ${whole} now.\n`, t("example"), t("example"));
  add(`${kind} alone in paragraph`, `Intro.\n\n${whole}\n\nAfter.\n`, t("https"), t("example"));
  add(`${kind} alone in item`, `- one\n- ${whole}\n`, t("example"), t("example"));
  add(`${kind} alone in cell`, TABLE(whole), t("example"), t("example"));
}
add("image alone in paragraph", `Intro.\n\n${IMG}\n\nAfter.\n`, t("Intro."), after());
add("image alone in item", `- one\n- ${IMG}\n`, t("one"), after());
add("image alone in cell", TABLE(IMG), t("b"), after());
add("linked image end", `Intro.\n\nSee [${IMG}](page.md) now.\n`, t("See"), after());
add("linked image start", `Intro.\n\nSee [${IMG}](page.md) now.\n`, before(), t("now"));
add("linked image first", `Intro.\n\n[${IMG}](page.md)\n\nAfter.\n`, t("Intro."), after());
add("image title", `See ![alt text](a.png "T (x)") now.\n`, t("See"), after());
add("image parens url", `See ![alt text](a_(1).png) now.\n`, t("See"), after());
add("image nested brackets", `See ![alt [two] text](a.png) now.\n`, t("See"), after());
add("image reference", `See ![alt text][pic] now.\n\n[pic]: a.png\n`, t("See"), after());
add("image shortcut", `See ![pic] now.\n\n[pic]: a.png\n`, t("See"), after());
add("image collapsed", `See ![pic][] now.\n\n[pic]: a.png\n`, t("See"), after());
add("image wrapped alt", `See ![alt\ntext](a.png) now.\n`, t("See"), after());
add("image wrapped alt start", `See ![alt\ntext](a.png) now.\n`, before(), t("now"));
add("image wrapped title", `See ![alt](a.png "a long\ntitle") now.\n`, t("See"), after());
add("image wrapped title other words", `See ![alt](a.png "a long\ntitle") now.\n`, t("See"), t("See"));
add("image wrapped destination", `See ![alt](\na.png) now.\n`, t("See"), after());
add("image wrapped alt in quote", `Intro.\n\n> See ![alt\n> text](a.png) now.\n`, t("See"), after());
add("image wrapped alt in item", `- one\n- see ![alt\n  text](a.png) now\n`, t("see"), after());
add("image wrapped alt in note", `Intro.\n\n:::{note}\nSee ![alt\ntext](a.png) now.\n:::\n`, t("See"), after());
add("linked image wrapped alt", `See [![alt\ntext](a.png)](b.md) now.\n`, t("See"), after());
add("email autolink", `Write <ada@example.com> now.\n`, t("Write"), t("ada"));
add("www bare", `See www.example.com/x now.\n`, t("See"), t("example"));
add("bare trailing dot", `See https://example.com/x.\n`, t("See"), t("example"));
add("bare in parens", `See (https://example.com/x) now.\n`, t("See"), t("example"));
add("bare in link text end", `See [go https://example.com/x](page.md) now.\n`, t("See"), t("example"));
add("bare in link text whole", `See [go https://example.com/x](page.md) now.\n`, t("https://example.com/x"), t("https://example.com/x"));
add("html img", `See <img src="a.png" alt="alt text"> now.\n`, t("See"), after());
add("html img start", `See <img src="a.png" alt="alt text"> now.\n`, before(), t("now"));
add("html img in cell", TABLE(`x <img src="a.png" alt="alt text"> y`), t("x"), after());
add("diagram image lone", `Intro.\n\n![alt text](d.mmd)\n\nAfter.\n`, t("Intro."), t("After."));
add("diagram image in sentence", `Intro.\n\nSee ![alt text](d.mmd) now.\n`, t("See"), t("now"));
add("two images", `Intro.\n\nSee ![one](a.png) ![two](a.png) now.\n`, t("See"), after(1));
add("image with attrs", `Intro.\n\nSee ![alt text](a.png){width=50%} now.\n`, t("See"), after());
add("image in emphasis", `Intro.\n\nSee *![alt text](a.png)* now.\n`, t("See"), after());

// Inspector item 1: a cell that starts with an image or <img>.
const ROW = (cell) => `Intro.\n\n| Step | Look |\n| --- | --- |\n| Login | ${cell} |\n| Logout | text |\n\nAfter.\n`;
for (const [kind, cell] of [["image", "![alt](a.png)"], ["img", `<img src="a.png" alt="alt">`], ["IMG", `<IMG SRC="a.png" ALT="alt">`], ["linked", "[![alt](a.png)](b.md)"]]) {
  add(`1 ${kind}: word of the other cell`, ROW(cell), t("Login"), t("Login"));
  add(`1 ${kind}: word of another row`, ROW(cell), t("Logout"), t("Logout"));
  add(`1 ${kind}: header word`, ROW(cell), t("Look"), t("Look"));
  add(`1 ${kind}: end in the image`, ROW(cell), t("Login"), after());
  add(`1 ${kind}: start in the image`, ROW(cell), before(), t("Logout"));
  add(`1 ${kind}: first cell is an image`, `Intro.\n\n| Look | Step |\n| --- | --- |\n| ${cell} | Login |\n`, t("Login"), t("Login"));
  add(`1 ${kind}: header cell is an image`, `Intro.\n\n| ${cell} | Step |\n| --- | --- |\n| a | Login |\n`, t("Login"), t("Login"));
}
add("1 bare rows image", `Intro.\n\nStep | Look\n--- | ---\nLogin | ![alt](a.png)\n`, t("Login"), t("Login"));

// Inspector item 2: markup before an image.
const MARKUP = {
  "link then image": "[docs](b.md) ![i](a.png)",
  "two linked images": "[![i](a.png)](b.md) [![j](a.png)](c.md)",
  "two linked images no space": "[![i](a.png)](b.md)[![j](a.png)](c.md)",
  "a img": "<a href=b.md><img src=a.png alt=i></a>",
  "br image": "x<br>![i](a.png)",
  "nbsp image": "&nbsp;![i](a.png)",
  "reference link then image": "[docs][d] ![i](a.png)",
  "emphasis then image": "**bold** ![i](a.png)",
  "autolink then image": "<https://e.org/x> ![i](a.png)",
  "code then image": "`c` ![i](a.png)",
};
for (const [kind, w] of Object.entries(MARKUP)) {
  const tail = kind.includes("reference") ? "\n[d]: b.md\n" : "";
  const images = (w.match(/!\[|<img/giu) ?? []).length - 1;
  add(`2 ${kind}: para, other words`, `Intro.\n\nSee ${w} now.\n${tail}`, t("now"), t("now"));
  add(`2 ${kind}: para, end in image`, `Intro.\n\nSee ${w} now.\n${tail}`, t("See"), after(images));
  add(`2 ${kind}: para, start in image`, `Intro.\n\nSee ${w} now.\n${tail}`, before(images), t("now"));
  add(`2 ${kind}: cell, other cell`, TABLE(w) + tail, t("z"), t("z"));
  add(`2 ${kind}: cell, end in image`, TABLE(w) + tail, t("b"), after(images));
}
add("2 hard break image: other words", "Intro.\n\nSee x\\\n![i](a.png) now.\n", t("See"), t("x"));
add("2 hard break image: end", "Intro.\n\nSee x\\\n![i](a.png) now.\n", t("See"), after());
add("2 hard break image: start", "Intro.\n\nSee x\\\n![i](a.png) now.\n", before(), t("now"));
add("2 hard break two spaces image: end", "Intro.\n\nSee x  \n![i](a.png) now.\n", t("See"), after());

// Inspector item 3: a bare URL followed by something that ends it.
const FOLLOW = {
  "backslash break": ["https://e.org/x\\\nnext", ""],
  "code span": ["https://e.org/x`c` next", ""],
  "role": ["https://e.org/x{abbr}`HTML (markup)` next", ""],
  "math": ["https://e.org/x$a+b$ next", ""],
  "footnote": ["https://e.org/x[^1] next", "\n[^1]: The note.\n"],
  "strike": ["https://e.org/x~~s~~ next", ""],
  "emphasis": ["https://e.org/x*e* next", ""],
  "strong underscore space": ["https://e.org/x **e** next", ""],
  "escape": ["https://e.org/x\\_y next", ""],
  "entity": ["https://e.org/?a=1&amp;b=2 next", ""],
  "br tag": ["https://e.org/x<br>next", ""],
  "intraword underscores": ["https://e.org/a_b_c next", ""],
};
for (const [kind, [w, tail]] of Object.entries(FOLLOW)) {
  const source = `Intro.\n\nSee ${w} end.\n${tail}`;
  const last = kind === "escape" ? "https://e.org/x_y" : kind === "entity" ? "https://e.org/?a=1&b=2" : kind === "intraword underscores" ? "https://e.org/a_b_c" : "https://e.org/x";
  add(`3 ${kind}: to the end of the URL`, source, t("See"), t(last));
  add(`3 ${kind}: inside the URL`, source, t("See"), t("e.org"));
  add(`3 ${kind}: from inside the URL`, source, t("e.org"), t("next"));
  add(`3 ${kind}: the URL itself`, source, t(last), t(last));
  if (!w.includes("\n")) add(`3 ${kind}: cell, inside the URL`, TABLE(w) + tail, t("b"), t("e.org"));
}

// Inspector item 4: URLs inside underscore emphasis.
for (const [kind, w, url] of [
  ["_https_", "_https://e.org/x_", "https://e.org/x"],
  ["__url__", "__https://e.org/x__", "https://e.org/x"],
  ["_www_", "_www.e.org_", "www.e.org"],
  ["___url___", "___https://e.org/x___", "https://e.org/x"],
  ["*url*", "*https://e.org/x*", "https://e.org/x"],
  ["_see url_", "_go https://e.org/x_", "https://e.org/x"],
  ["intraword", "ab_https://e.org/x", "https://e.org/x"],
]) {
  for (const [where, source] of [["para", `Intro.\n\nSee ${w} now.\n`], ["cell", TABLE(`See ${w} now`)], ["note", `Intro.\n\n:::{note}\nSee ${w} now.\n:::\n`]]) {
    add(`4 ${kind} ${where}: end inside`, source, t("See"), t("e.org", 1, 3));
    add(`4 ${kind} ${where}: start inside`, source, t("e.org", 1, 3), t("now"));
    add(`4 ${kind} ${where}: the URL`, source, t(url), t(url));
  }
}

// Inspector minors: uppercase and wrapped img.
for (const [kind, w] of [
  ["IMG", `<IMG SRC="a.png" ALT="alt">`],
  ["wrapped img tag", `<img src="a.png"\nalt="alt">`],
  ["wrapped img value", `<img src="a.png" alt="a long\nalt">`],
]) {
  add(`m ${kind}: end`, `Intro.\n\nSee ${w} now.\n`, t("See"), after());
  add(`m ${kind}: start`, `Intro.\n\nSee ${w} now.\n`, before(), t("now"));
  add(`m ${kind}: other words`, `Intro.\n\nSee ${w} now.\n`, t("now"), t("now"));
}
add("m wrapped img tag opens the paragraph", `Intro.\n\n<img src="a.png"\nalt="alt"> now.\n`, t("Intro."), after());
add("m wrapped img tag in quote", `Intro.\n\n> See <img src="a.png"\n> alt="alt"> now.\n`, t("See"), after());

// Round 9's other forms.
add("inline math dollars", `See $$a+b$$ here now.\n`, t("See"), t("here"));
add("backslash literal before next item", `Intro.\n\n- one\\\n- Two words\n`, t("Two", 1, 0), t("Two"));
module.exports = cases;
