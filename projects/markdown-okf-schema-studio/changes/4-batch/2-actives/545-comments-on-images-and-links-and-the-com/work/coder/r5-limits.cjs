// Round 5: which of the documented known limits still widen, on the worktree, e315377 and f2fb635.
// node --import ./scripts/register-myst-patches.mjs <this> from the worktree root.
"use strict";
const lib = require("./r5-lib.cjs");

const x = "x[^1]\n\n[^1]: First note.\n\n";
const term = "Term\n: First text.\n\n";
const later = (head, body) => `${head}${body.replace(/^/gm, "    ")}\n`;
const note = (body) => `:::{note}\n${body}\n:::\n`;
const bare = "- Alpha | Beta\n  --- | ---\n  cell | more";
const heading = "- ## Title\n  alpha bravo";
const math = "plain words\n$$\nx\n$$";
const table = "> | alpha | bravo |\n> | --- | --- |\n> | cell | more |";
const loose = "> alpha | bravo\n> --- | ---\n> cell | more";

const two = "- ## Title\n  alpha bravo\n  charlie delta";
const cases0 = [
  ["fn-two", later("x[^1]\n\nMiddle.\n\n[^1]: First.\n\n", two), ["Title", "alpha", "bravo", "charlie", "delta"]],
  ["dl-two", later(term, two), ["Title", "alpha", "bravo", "charlie", "delta"]],
  ["note-two", note(two), ["Title", "alpha", "bravo", "charlie", "delta"]],
  ["top-two", `${two}\n`, ["Title", "alpha", "bravo", "charlie", "delta"]],
  ["fn-blank", later(x, "- ## Title\n\n  alpha bravo"), ["Title", "alpha"]],
  ["fn-only-heading", later(x, "- ## Title"), ["Title"]],
  ["fn-first-heading", `x[^1]\n\n[^1]: - ## Title\n      alpha bravo\n`, ["Title", "alpha", "bravo"]],
];
const cases = process.argv[2] === "heading" ? cases0 : [
  ["fn-quote-table", later(x, table), ["alpha", "bravo", "cell", "more"]],
  ["dl-quote-table", later(term, table), ["alpha", "bravo", "cell", "more"]],
  ["fn-quote-loose", later(x, loose), ["alpha", "bravo", "cell", "more"]],
  ["dl-quote-loose", later(term, loose), ["alpha", "bravo", "cell", "more"]],
  ["top-item-table", `${bare}\n`, ["Alpha", "Beta", "cell", "more"]],
  ["fn-item-table", later(x, bare), ["Alpha", "Beta", "cell", "more"]],
  ["dl-item-table", later(term, bare), ["Alpha", "Beta", "cell", "more"]],
  ["note-item-table", note(bare), ["Alpha", "Beta", "cell", "more"]],
  ["top-heading", `${heading}\n`, ["Title", "alpha", "bravo"]],
  ["quote-heading", `> - ## Title\n>   alpha bravo\n`, ["Title", "alpha", "bravo"]],
  ["fn-heading", later(x, heading), ["Title", "alpha", "bravo"]],
  ["dl-heading", later(term, heading), ["Title", "alpha", "bravo"]],
  ["note-heading", note(heading), ["Title", "alpha", "bravo"]],
  ["top-math", `${math}\n`, ["plain", "words"]],
  ["quote-math", `> plain words\n> $$\n> x\n> $$\n`, ["plain", "words"]],
  ["item-math", `- plain words\n  $$\n  x\n  $$\n`, ["plain", "words"]],
  ["note-math", note(math), ["plain", "words"]],
  ["fn-first-math", `x[^1]\n\n[^1]: plain words\n    $$\n    x\n    $$\n`, ["plain", "words"]],
  ["fn-later-math", later(x, math), ["plain", "words"]],
  ["dl-first-math", `Term\n: plain words\n  $$\n  x\n  $$\n`, ["plain", "words"]],
  ["dl-later-math", later(term, math), ["plain", "words"]],
  ["fn-later-quote-math", later(x, "> plain words\n> $$\n> x\n> $$"), ["plain", "words"]],
  ["fn-later-item-math", later(x, "- plain words\n  $$\n  x\n  $$"), ["plain", "words"]],
  ["dl-later-item-math", later(term, "- plain words\n  $$\n  x\n  $$"), ["plain", "words"]],
  ["top-item-dash", "- | -\n", ["|", "-"]],
  ["fn-later-item-dash", later(x, "- | -"), ["|", "-"]],
];

const path = require("node:path");
const strip = (text) => String(text).replace(/\s+|↩︎?/gu, "");

/** The text between the two marker elements, none where the end element comes first (as the page). */
async function highlight(written) {
  const { renderMyst } = require(path.join(process.cwd(), "out/src/core/render/mystRenderer.js"));
  const { parseHtml } = require(path.join(process.cwd(), "out/test/core/render/dom.js"));
  const full = written.split("{S}").join(lib.SM).split("{E}").join(lib.EM).replace("[T]", "");
  let inside = false;
  let started = false;
  let reversed = false;
  let text = "";
  const visit = (node) => {
    const names = (node.attrs ?? []).map((a) => a.name);
    if (names.includes("data-okf-comment-start")) inside = started = true;
    if (names.includes("data-okf-comment-end")) {
      if (!started) reversed = true;
      inside = false;
    }
    if (node.nodeName === "#text" && inside) text += node.value;
    for (const child of node.childNodes ?? []) visit(child);
  };
  visit(parseHtml((await renderMyst(full)).html));
  return reversed ? "" : strip(text);
}

/** "exact" where the page highlights the word alone, else the start of what it highlights. */
async function state(written, word) {
  if (!written.includes("{S}")) return written.slice(0, 24);
  const seen = await highlight(written);
  return seen === strip(word) ? "exact" : `wide[${seen.slice(0, 24)}]`;
}

(async () => {
  for (const [name, source, picks] of cases) {
    const page = await lib.T.head.frames.renderPage(source);
    const list = lib.words(page);
    const out = [];
    for (const word of picks) {
      let i = -1;
      list.forEach((item, n) => {
        if (item.w === word) i = n;
      });
      if (i < 0) {
        out.push(`${word}: absent`);
        continue;
      }
      const edge = lib.edges(page, list, i, i);
      const found = [];
      for (const k of ["head", "e315", "base"]) found.push(await state(await lib.comment(k, source, edge), word));
      const one = (k) => {
        const copied = lib.copy(k, source, edge)[0];
        return copied === word ? "word" : copied === null ? "none" : "more";
      };
      out.push(`${word} ${found.join("/")} copy ${["head", "e315", "base"].map(one).join("/")}`);
    }
    console.log(`${name}: ${out.join("; ")}`);
  }
})().catch((error) => { console.error(error); process.exit(1); });
