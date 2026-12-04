// Round 5: sweeps e315377 ("base" below) against worktree alignment: every text of every mapped element of the
// rendered page, over every line window of its height. Sources: generated backslash forms, or the
// repository's Markdown files ("md").
const fs = require("fs"), path = require("path"), { execFileSync } = require("child_process");
const root = process.cwd();
const req = (p) => require(path.join(root, "out", p));
const base = require(path.join(root, "out/r5-e315/out/src/core/mapping/rawCopyAlignment.js"));
// A second argument names another compiled tree to judge in place of the worktree (the committed head).
const mod = require.main === module && process.argv[3] ? require(path.resolve(process.argv[3], "src/core/mapping/rawCopyAlignment.js")) : req("src/core/mapping/rawCopyAlignment.js");
const { renderPage } = req("test/core/mapping/rawCopyFrames.js");
const { classify } = require("../scratch/r3-oracle.cjs");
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

const children = (n) => n.childNodes || [];
/** The distinct (line, endLine, text) of the edges a selection can read on the page. */
function edges(page) {
  const found = new Map();
  const visit = (node) => {
    if (node.nodeName === "#text" ? node.value.trim() !== "" : node.tagName === "img") {
      const point = node.nodeName === "#text" ? { node, offset: node.value.search(/\S/) } : { node: node.parentNode, offset: node.parentNode.childNodes.indexOf(node) };
      const edge = page.tree.edge(point, "start");
      const frame = edge.frames[edge.frames.length - 1];
      if (frame && edge.text && !edge.opening && !edge.frames.some((f) => f.atomic)) {
        const line = frame.line, endLine = Math.max(frame.line, frame.endLine);
        found.set(JSON.stringify([line, endLine, edge.text]), { line, endLine, text: edge.text });
      }
    }
    children(node).forEach(visit);
  };
  visit(page.main);
  return [...found.values()];
}

const total = { sources: 0, elements: 0, calls: 0, same: 0, failed: 0 };
const diffs = [];
const unmapped = { base: 0, next: 0 };
async function sweep(source, label, windows) {
  let page;
  try { page = await renderPage(source); } catch (error) { total.failed += 1; return; }
  total.sources += 1;
  const table = base.buildLineTable(source);
  for (const { line, endLine, text } of edges(page)) {
    const rendered = base.renderedCharacters(text);
    if (!rendered.length || line < 1 || endLine > table.starts.length) continue;
    total.elements += 1;
    const height = endLine - line;
    const ranges = [];
    if (windows) for (let first = 1; first + height <= table.starts.length; first += 1) ranges.push([first, first + height]);
    else for (let first = Math.max(1, line - 3); first <= line + 3 && first + height <= table.starts.length; first += 1) ranges.push([first, first + height]);
    // The comment placement also reads from the first line to the end of the paragraph.
    for (let last = endLine + 1; last <= Math.min(table.starts.length, endLine + 3); last += 1) ranges.push([line, last]);
    for (const [first, last] of ranges) {
      const a = base.alignRendered(source, table, first, last, rendered);
      const b = mod.alignRendered(source, table, first, last, rendered);
      total.calls += 1;
      const own = first === line && last === endLine;
      if (own && !a) unmapped.base += 1;
      if (own && !b) unmapped.next += 1;
      if (JSON.stringify(a) === JSON.stringify(b)) total.same += 1;
      else diffs.push({ source, first, last, rendered, a: a ?? null, b: b ?? null, from: label, own });
    }
  }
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
if (require.main === module) (async () => {
  const mode = process.argv[2];
  if (mode === "both") process.env.BOTH = "1";
  if (mode === "md") {
    const files = execFileSync("git", ["ls-files", "-z", "*.md"], { cwd: root, encoding: "utf8" }).split("\0").filter(Boolean);
    for (const file of files) await sweep(fs.readFileSync(path.join(root, file), "utf8").replace(/^﻿/, ""), file, false);
  } else for (const [name, source] of mode === "r4" ? round4() : mode === "deep" ? deepQuotes() : generated()) await sweep(source, name, true);
  console.log(total, "own element unmapped: base", unmapped.base, "worktree", unmapped.next);
  const count = {}, odd = [], byLabel = {};
  const verdicts = new Map();
  for (const d of diffs) {
    const key0 = JSON.stringify([d.source, d.rendered, d.a, d.b]);
    if (!verdicts.has(key0)) verdicts.set(key0, await classify(d));
    const v = verdicts.get(key0);
    const bad = v.kind.startsWith("REGRESSION") || v.problems.length > 0 || (v.base && v.base.length === 0);
    const key = v.kind + (bad ? " [to inspect]" : " [proved]") + (d.own ? " own element" : " other window");
    count[key] = (count[key] || 0) + 1;
    if (bad) odd.push({ kind: v.kind, own: d.own, from: d.from, source: d.source, lines: [d.first, d.last], rendered: d.rendered.join(""), problems: v.problems, base: v.base, a: d.a && d.a.map((s) => d.source.slice(s.start, s.end)).join("¦"), b: d.b && d.b.map((s) => d.source.slice(s.start, s.end)).join("¦") });
  }
  console.log("differences", diffs.length, count);
  console.log("e315 aligned and the worktree differs:", diffs.filter((d) => d.a).length);
  fs.writeFileSync(path.join(__dirname, `r5-sweep-${mode || "gen"}${process.env.BOTH ? "-both" : ""}${process.argv[3] ? "-head" : ""}.odd.json`), JSON.stringify(odd, null, 1));
})();
