// Round 4: the selection ends the page posts for a word, to write the tests with. Run from the worktree root:
// node --import ./scripts/register-myst-patches.mjs <this>
const path = require("path");
const req = (p) => require(path.join(process.cwd(), "out", p));
const { renderPage } = req("test/core/mapping/rawCopyFrames.js");
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
const cases = [
  [dl("Alpha | Beta\n--- | ---\ncell | more"), "cell"],
  [dl("> [!NOTE]\n> alpha bravo"), "alpha"],
  [dl("- alpha bravo\n  charlie delta"), "bravo"],
  [dl("- alpha bravo\n  charlie delta"), "charlie"],
  [dl("> ## alpha bravo"), "alpha"],
  [dl("> - alpha bravo"), "alpha"],
  [fn("> ## alpha bravo"), "alpha"],
  [fn("> - alpha bravo"), "alpha"],
];

(async () => {
  for (const [source, word] of cases) {
    const page = await renderPage(source);
    const found = [];
    const visit = (node) => {
      if (node.nodeName === "#text" && node.value.includes(word)) found.push(node);
      (node.childNodes || []).forEach(visit);
    };
    visit(page.main);
    const node = found[0];
    const offset = node.value.indexOf(word);
    const edge = page.tree.edge({ node, offset }, "start");
    const frame = edge.frames[edge.frames.length - 1];
    console.log(JSON.stringify(source), word, JSON.stringify({ line: frame.line, endLine: frame.endLine, text: edge.text, offset: edge.offset }));
  }
})();
