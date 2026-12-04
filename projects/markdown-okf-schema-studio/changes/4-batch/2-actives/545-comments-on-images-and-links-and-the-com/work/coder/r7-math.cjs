// Round 7: which places of a paragraph that display math follows take exact markers, and the `(tgt)=`
// limit. A selection of the word `plain` (or `alpha`), base and worktree. Run from the worktree root.
"use strict";
const L = require("./r6-lib.cjs");

const M = (p) => `$$\n${p}x = 1\n${p}$$\n`.replace(/x = 1\n(\s*(?:>\s*)*)\$\$/u, `x = 1\n$1$$$$`);
const math = (first, p) => `${first}\n${p}$$\n${p}x = 1\n${p}$$\n`;
const FORMS = [
  ["top", math("plain words", "")],
  ["quote", math("> plain words", "> ")],
  ["item", math("- plain words", "  ")],
  ["item among others", `${math("- plain words", "  ")}- other\n`],
  ["second item", math("- one\n- plain words", "  ")],
  ["ordered item", math("1. plain words", "   ")],
  ["task item", math("- [ ] plain words", "  ")],
  ["nested item", math("- one\n  - plain words", "    ")],
  ["item second paragraph", math("- one\n\n  plain words", "  ")],
  ["loose item", `${math("- plain words", "  ")}\n- other\n`],
  ["quote item", math("> - plain words", ">   ")],
  ["quote item second paragraph", math("> - one\n>\n>   plain words", ">   ")],
  ["item quote", math("- > plain words", "  > ")],
  ["alert", math("> [!NOTE]\n> plain words", "> ")],
  ["alert item", math("> [!NOTE]\n> - plain words", ">   ")],
  ["colon note", `:::{note}\n${math("plain words", "")}:::\n`],
  ["colon note item", `:::{note}\n${math("- plain words", "  ")}:::\n`],
  ["backtick note item", `\`\`\`{note}\n${math("- plain words", "  ")}\`\`\`\n`],
  ["dropdown item", `:::{dropdown} T\n${math("- plain words", "  ")}:::\n`],
  ["footnote first", `x[^1]\n\n${math("[^1]: plain words", "    ")}`],
  ["definition first", math("Term\n: plain words", "  ")],
  ["definition item", math("Term\n: - plain words", "    ")],
  ["later footnote part", `x[^1]\n\n${math("[^1]: First.\n\n    plain words", "    ")}`],
  ["tgt in item", "- one\n\n  (tgt)=\n  alpha words\n"],
  ["tgt in item, tight", "- one\n  (tgt)=\n  alpha words\n"],
  ["tgt at item start", "- (tgt)=\n  alpha words\n"],
  ["tgt top", "Before.\n\n(tgt)=\nalpha words\n"],
  ["tgt in quote", "> one\n>\n> (tgt)=\n> alpha words\n"],
  ["tgt in note", ":::{note}\none\n\n(tgt)=\nalpha words\n:::\n"],
];

(async () => {
  for (const [tag, form] of FORMS) {
    // A paragraph before: the start marker then ends its line, so a block marker means widening.
    const source = tag === "tgt top" ? form : `Before.\n\n${form}`;
    const word = tag.startsWith("tgt") ? "alpha" : "plain";
    const out = [];
    for (const k of ["base", "head"]) {
      const page = await L.tree(k).frames.renderPage(source);
      const list = L.words(page);
      const i = list.findIndex((w) => w.w === word);
      if (i < 0) {
        out.push("no word");
        continue;
      }
      const written = await L.comment(k, source, L.edges(page, list, i, i));
      out.push(written.replace(/\n*\[T\]\n?/u, ""));
    }
    // Exact: the end marker is right after the word.
    const exact = (written) => written.includes(`${word}{E}`);
    const shown = await L.shows(out[1]);
    console.log(`[${tag}] ${exact(out[1]) ? "EXACT" : "wider"} base ${exact(out[0]) ? "EXACT" : "wider"} same ${out[0] === out[1]} highlights ${JSON.stringify(shown.text)} ${JSON.stringify(out[1])}`);
  }
})();
