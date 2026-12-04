// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file>
// How Studio, markdown-it and the source scanner read later indented paragraphs.
const root = process.cwd().replace(/\\/g, "/");
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const { scanSource } = require(`${root}/out/src/core/mapping/rawCopyScan.js`);
const { topLevelBlocks } = require(`${root}/out/src/core/comments/inFileSource.js`);
const MarkdownIt = require(`${root}/node_modules/markdown-it`);

const CASES = {
  footnote: "x[^1]\n\n[^1]: First.\n\n    Second plain words here\n",
  footnote8: "x[^1]\n\n[^1]: First.\n\n        Second plain words here\n",
  footnoteWords: "x[^1]\n\n[^1]: First words here.\n\n    Second plain words here\n    more words\n\n    Third paragraph.\n",
  deflist: "Term\n: First.\n\n    Second plain words here\n",
  deflistTwo: "Term\n: First.\n\n  Second plain words here\n",
  deflist6: "Term\n: First.\n\n      Second plain words here\n",
  deflistMore: "Term\n: First words.\n\n    Second plain words here\n    more words\n\n    Third paragraph.\n\nOther\n: Def.\n",
  quoteFootnote: "x[^1]\n\n> [^1]: First.\n>\n>     Second plain words here\n",
  noteDeflist: ":::{note}\nTerm\n: First.\n\n    Second plain words here\n:::\n",
  itemFootnote: "- x[^1]\n\n  [^1]: First.\n\n      Second plain words here\n- two\n",
  fnList: "x[^1]\n\n[^1]: First.\n\n    - item words here\n",
  defList: "Term\n: First.\n\n    - item words here\n",
};

(async () => {
  const md = new MarkdownIt({ html: true });
  const only = process.argv[2];
  for (const [name, source] of Object.entries(CASES)) {
    if (only && name !== only) continue;
    console.log(`\n=== ${name} ${JSON.stringify(source)}`);
    console.log((await renderMyst(source)).html);
    console.log("--- plain\n" + md.render(source));
    console.log("--- scan " + scanSource(source).lines.map((l, i) => `${i}:${l.kind}${l.para >= 0 ? "#" + l.para : ""}[${l.chain.map((c) => c.node.kind)}]`).join(" "));
    console.log("--- nodes " + scanSource(source).nodes.map((n) => `${n.kind}(${n.firstLine}-${n.lastLine})`).join(" "));
    console.log("--- blocks " + JSON.stringify(await topLevelBlocks(source)));
  }
})();
