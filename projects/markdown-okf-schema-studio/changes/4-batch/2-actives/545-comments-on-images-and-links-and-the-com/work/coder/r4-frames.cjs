// The frames and the HTML of a source. Run from the worktree root:
// node --import ./scripts/register-myst-patches.mjs <this> <cases.cjs> <name filter>
const path = require("path");
const req = (p) => require(path.join(process.cwd(), "out", p));
const { renderPage } = req("test/core/mapping/rawCopyFrames.js");
const { renderMyst } = req("src/core/render/mystRenderer.js");

(async () => {
  const filter = new RegExp(process.argv[3]);
  for (const [name, source, words] of require(path.resolve(process.argv[2]))) {
    if (!filter.test(name)) continue;
    console.log(`## ${name}`);
    console.log((await renderMyst(source)).html);
    const page = await renderPage(source);
    const visit = (node) => {
      if (node.nodeName === "#text" && words.some((word) => node.value.includes(word))) {
        const edge = page.tree.edge({ node, offset: 0 }, "start");
        console.log(JSON.stringify(node.value), JSON.stringify(edge.frames.map((f) => [f.line, f.endLine])));
      }
      (node.childNodes || []).forEach(visit);
    };
    visit(page.main);
  }
})();
