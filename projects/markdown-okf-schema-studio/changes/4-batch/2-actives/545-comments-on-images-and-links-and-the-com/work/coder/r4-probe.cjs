// Probe of one or more sources: for every word of the page, the comment placement on that word and
// "Copy as Markdown" of it. Run from the worktree root:
// node --import ./scripts/register-myst-patches.mjs <this> <cases.cjs> [name filter] [other tree]
const path = require("path");
const root = process.argv[4] || process.cwd();
const req = (p) => require(path.join(root, "out", p));
const { renderPage } = req("test/core/mapping/rawCopyFrames.js");
const { planNewThread } = req("src/core/comments/inFilePlacement.js");

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "why?" }] };

function textNodes(page) {
  const found = [];
  const visit = (node) => {
    if (node.nodeName === "#text" && node.value.trim() !== "") found.push(node);
    (node.childNodes || []).forEach(visit);
  };
  visit(page.main);
  return found;
}

(async () => {
  const cases = require(path.resolve(process.argv[2]));
  const filter = process.argv[3] && new RegExp(process.argv[3]);
  for (const [name, source, words] of cases) {
    if (filter && !filter.test(name)) continue;
    const page = await renderPage(source);
    console.log(`## ${name} ${JSON.stringify(source)}`);
    for (const word of words) {
      const node = textNodes(page).find((n) => n.value.includes(word));
      if (!node) { console.log(`  ${word}: not on the page`); continue; }
      const offset = node.value.indexOf(word);
      const start = page.tree.edge({ node, offset }, "start");
      const end = page.tree.edge({ node, offset: offset + word.length }, "end");
      const copy = page.tree.copy
        ? page.tree.copy.rawMarkdownForSelection(source, start, end, { balanceEdges: false })
        : req("src/core/mapping/rawCopy.js").rawMarkdownForSelection(source, start, end, { balanceEdges: false });
      const posted = (edge) => {
        const frame = edge.frames[edge.frames.length - 1];
        return { line: frame.line, endLine: Math.max(frame.line, frame.endLine), text: edge.text, offset: edge.offset };
      };
      let placed = "no frame";
      if (start.frames.length && end.frames.length) {
        const result = await planNewThread(source, { kind: "range", start: posted(start), end: posted(end) }, THREAD);
        if ("refused" in result) placed = result.refused;
        else {
          // The product's own applier: two insertions at one offset keep their order.
          const text = req("src/core/edits/textEdit.js").applyTextEdits(source, result.edits);
          placed = text.replace(/<!-- COMMENT:t_1:thread[\s\S]*?-->/u, "[T]").replaceAll("<!-- COMMENT:t_1:start -->", "{S}").replaceAll("<!-- COMMENT:t_1:end -->", "{E}");
        }
      }
      console.log(`  ${word}: copy ${JSON.stringify(copy)}\n    comment ${JSON.stringify(placed)}`);
    }
  }
})().catch((error) => { console.error(error); process.exit(1); });
