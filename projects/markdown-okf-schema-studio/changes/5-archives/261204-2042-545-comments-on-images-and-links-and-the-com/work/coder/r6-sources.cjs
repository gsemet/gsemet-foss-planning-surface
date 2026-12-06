// Round 6: the generators of r5-sweep.cjs (round4, deepQuotes, generated) without its alignment trees.
"use strict";
const B = "\\";
/** Round 4: lazy lines, and a line before another block that ends the paragraph. */
function round4() {
  const out = [];
  const tails = ["", B, B + B, "  "];
  const blocks = {
    div: "<div>raw</div>", comment: "<!-- c -->", pre: "<pre>x</pre>", span: "<span>inline</span>", custom: "<x-y>z</x-y>",
    heading: "# Head", hash: "#nothead", star: "***", under: "___", dash: "---", dashes: "- - -", math: "$$\na\n$$",
    table: "| H |\n| - |", bare: "H | I\n--- | ---", notTable: "H | I\n- | -", pipeWords: "a | b", target: "(tgt)=", parens: "(not) a target",
    percent: "% note", percentWord: "100% sure", plus: "+++", def: "[^1]: n", ref: "[^1] words", link: "[a]: u", quote: "> q", deeper: "> > q",
    bullet: "- a", one: "1. a", two: "2. a", fence: "```\nc\n```", colon: ":::{note}\nc\n:::", dl: ": a", plain: "more words", equals: "===",
  };
  for (const tail of tails) for (const [name, block] of Object.entries(blocks)) {
    const line = `plain words${tail}`;
    out.push([`top-${name}`, `Intro.\n\n${line}\n${block}\n\nAfter.\n`]);
    out.push([`quote-${name}`, `Intro.\n\n> ${line}\n> ${block.replace(/\n/g, "\n> ")}\n\nAfter.\n`]);
    out.push([`lazy-${name}`, `Intro.\n\n> ${line}\n${block}\n\nAfter.\n`]);
    out.push([`list-${name}`, `- ${line}\n  ${block.replace(/\n/g, "\n  ")}\n- other\n`]);
    out.push([`note-${name}`, `:::{note}\n${line}\n${block}\n:::\n`]);
    out.push([`fn-${name}`, `x[^2]\n\n[^2]: First.\n\n    ${line}\n    ${block.replace(/\n/g, "\n    ")}\n`]);
    out.push([`dl-${name}`, `Term\n: First.\n\n    ${line}\n    ${block.replace(/\n/g, "\n    ")}\n`]);
  }
  const notes = ["[^1]: like this.", "[^1]: `code` here", "[^1]:glued", "[^1] : spaced", "[^a b]: spaced label", "  [^1]: two in", "    [^1]: four in", "[^1]: [^2]: double", "see [^1]: mid"];
  const opens = ["> > deeper words", "> deeper words", "> > > three", "- item words", "> - item words", "- > quoted item", "1. > > deep item", "plain words", "[^3]: note words", "Term\n: def words", "> [!NOTE]\n> alert words", ":::{note}\nnote words", "> > deeper words\n> > again"];
  const prefixes = ["", ">", "> ", "> > ", "  ", "    "];
  for (const open of opens) for (const note of notes) for (const prefix of prefixes) {
    out.push(["lazynote", `Intro[^2].\n\n${open}\n${prefix}${note}\n\nAfter.\n`]);
    out.push(["lazynote-crlf", `Intro.\r\n\r\n${open.replace(/\n/g, "\r\n")}\r\n${prefix}${note}\r\nmore\r\n`]);
  }
  return out;
}

/** Round 4: a `>` indented four spaces or more, a marker or shown text. */
function deepQuotes() {
  const out = [];
  const lines = ["> words here", "> - item words", "> ## Head words", "> 1. one words", "> > deeper words", "> - [ ] task words", "> > - both words", "> [!NOTE]", "> | a | b |", "> `code` words", ">- tight", "> ![i](a.png) words", "> [^1]: like this.", "> : def words", "> ~~~", "> $x$ words", "> <!-- c -->", "> # ", "> -", "> 2) two words"];
  const opens = ["", "plain words", "- item words", "> quoted words", "Term\n: def words", "[^3]: note words", "```", "<div>"];
  const indents = ["    ", "      ", "        ", "\t"];
  for (const line of lines) for (const indent of indents) {
    for (const open of opens) {
      out.push(["deep-after", `Intro[^2].\n\n${open}${open ? "\n" : ""}${indent}${line}\n${indent}more words\n\nAfter.\n`]);
      out.push(["deep-apart", `Intro[^2].\n\n${open}\n\n${indent}${line}\n\nAfter.\n`]);
    }
    out.push(["deep-fn", `x[^2]\n\n[^2]: First.\n\n${indent}${line}\n${indent}${line}\n`]);
    out.push(["deep-dl", `Term\n: First.\n\n${indent}${line}\n${indent}${line}\n`]);
    out.push(["deep-list", `- item\n\n${indent}${line}\n${indent}more words\n`]);
    out.push(["deep-note", `:::{note}\nwords\n\n${indent}${line}\n:::\n`]);
    out.push(["deep-fence", `:::{note}\n\`\`\`text\n${indent}${line}\n\`\`\`\n:::\n`]);
  }
  return out;
}
function generated() {
  const ends = ["Match" + B, "C:" + B, "y" + B, "a " + B, "end" + B + B, "x" + B + B + B, "hard  ", B, "`a" + B + "`" + B, "**b**" + B, "<https://e.org/a>" + B, "![i](a.png)" + B, "w " + B + " "];
  const nexts = [
    "plain words here.", "`" + B + "d+` finds digits.", "**" + B + B + "n** is a newline.", "[" + B + B + "n](u) link.", B + B + "host" + B + "share is mounted.",
    B + "alpha letter.", B + "* star.", B + B, "*em " + B + "_x* end.", "![" + B + B + "a](a.png) pic.", "<kbd>" + B + "</kbd> key.", "$" + B + "alpha$ math.",
    "``" + B + "n`` tick.", "~~" + B + B + "s~~ struck.", "{kbd}`" + B + "` role.", "&#92; entity.", "a" + B + "b inside.", "2. " + B + B + "two.", "**" + B + "d** bold.",
    "_" + B + B + "u_ it.", "<span>" + B + "d</span> tag.", "<https://e.org/" + B + "d> auto.",
  ];
  const containers = {
    paragraph: (a, b) => `${a}\n${b}\n`,
    three: (a, b) => `${a}\n${b}\n${a}\n${b}\n`,
    apart: (a, b) => `${a}\n\n${b}\n`,
    note: (a, b) => `:::{note}\n${a}\n${b}\n:::\n`,
    noteEnd: (a, b) => `:::{note}\n${b}\n${a}\n:::\n`,
    backtickNote: (a, b) => "```{note}\n" + `${a}\n${b}\n` + "```\n",
    admonition: (a, b) => `:::{admonition} T\n${a}\n${b}\n:::\n`,
    dropdown: (a, b) => `:::{dropdown} T\n:open:\n${a}\n${b}\n:::\n`,
    quote: (a, b) => `> ${a}\n> ${b}\n`,
    lazyQuote: (a, b) => `> ${a}\n${b}\n`,
    nestedQuote: (a, b) => `> > ${a}\n> > ${b}\n`,
    quoteApart: (a, b) => `> ${a}\n>\n> ${b}\n`,
    alert: (a, b) => `> [!NOTE]\n> ${a}\n> ${b}\n`,
    thenQuote: (a, b) => `${a}\n> ${b}\n`,
    list: (a, b) => `- ${a}\n  ${b}\n- other\n`,
    lazyList: (a, b) => `- ${a}\n${b}\n`,
    items: (a, b) => `- ${a}\n- ${b}\n`,
    ordered: (a, b) => `1. ${a}\n2. ${b}\n`,
    looseList: (a, b) => `- ${a}\n  ${b}\n\n- ${b}\n  ${a}\n`,
    quotedList: (a, b) => `> - ${a}\n>   ${b}\n`,
    listQuote: (a, b) => `- > ${a}\n  > ${b}\n`,
    listTable: (a, b) => `:::{list-table}\n* - ${a}\n  - ${b}\n* - ${b}\n  - ${a}\n:::\n`,
    listTableTick: (a, b) => "```{list-table}\n" + `* - ${a}\n  - ${b}\n* - ${a}\n` + "```\n",
    listTableCell: (a, b) => `:::{list-table}\n* - ${a}\n    ${b}\n  - z\n* - ${b}\n  - ${a}\n:::\n`,
    footnote: (a, b) => `x[^1]\n\n[^1]: ${a}\n    ${b}\n`,
    footnoteLater: (a, b) => `x[^1]\n\n[^1]: First.\n\n    ${a}\n    ${b}\n`,
    definition: (a, b) => `Term\n: ${a}\n  ${b}\n`,
    term: (a, b) => `${a}\n: ${b}\n`,
    heading: (a, b) => `## ${a}\n${b}\n`,
    setext: (a, b) => `${a}\n===\n${b}\n`,
    pipeTable: (a, b) => `| h | i |\n|---|---|\n| ${a} | ${b} |\n`,
    bareTable: (a, b) => `h | i\n--- | ---\n${b} | ${a}\nc | d\n`,
    quoteTable: (a, b) => `> h | i\n> --- | ---\n> ${b} | ${a}\n`,
    pipeStart: (a, b) => `| ${a}\n${b}\n`,
    pipeEnd: (a, b) => `x | ${a}\n${b} |\n`,
    tab: (a, b) => `::::{tab-set}\n:::{tab-item} One\n${a}\n${b}\n:::\n::::\n`,
    comment: (a, b) => `${a}\n<!-- c -->\n${b}\n`,
    marker: (a, b) => `${a}\n<!-- COMMENT:t_1:start -->${b}<!-- COMMENT:t_1:end -->\n`,
    code: (a, b) => "```text\n" + `${a}\n${b}\n` + "```\n",
    thenFence: (a, b) => `${a}\n\`\`\`\n${b}\n\`\`\`\n`,
    thenHtml: (a, b) => `${a}\n<div>${b}</div>\n`,
    lineBlock: (a, b) => `| ${a}\n| ${b}\n`,
    crlf: (a, b) => `${a}\r\n${b}\r\n`,
    noEol: (a, b) => `${a}\n${b}`,
  };
  const BOTH = {
    endAfter: (a, b) => `${a}
${b}
tail${B}
`,
    listTableBoth: (a, b) => `:::{list-table}
* - ${a}
    ${b}
    tail${B}
* - z
:::
`,
    cellsBoth: (a, b) => `:::{list-table}
* - tail${B}
  - ${a}
    ${b}
* - ${b}
  - tail${B}
:::
`,
    quoteBoth: (a, b) => `> ${a}
> ${b} tail${B}
`,
    footBoth: (a, b) => `x[^1]

[^1]: ${a}
    ${b} tail${B}
`,
    backslashEnd: (a, b) => `${a}
${b}
${B}${B}
`,
    pipeish: (a, b) => `|${a}
${b} tail${B}
`,
  };
  const out = [];
  for (const [name, build] of Object.entries(process.env.BOTH ? BOTH : containers)) for (const a of ends) for (const b of nexts) out.push([name, build(a, b)]);
  return out;
}
module.exports = { round4, deepQuotes, generated };
