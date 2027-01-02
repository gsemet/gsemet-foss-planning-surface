// Verifier probe: the known gap on cards, grids and tab sets is the same on base and head.
// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file> <headRoot> <baseRoot>
const path = require("node:path");
const [head, base] = process.argv.slice(2).map((p) => require(path.join(path.resolve(p), "out/src/core/render/mystRenderer.js")));
const ALERT = "> [!NOTE]\n> Alerted.";
const blocks = {
  card: `:::{card} Title\n${ALERT}\n:::`,
  grid: `::::{grid} 2\n:::{grid-item-card} Title\n${ALERT}\n:::\n::::`,
  "tab-set": `::::{tab-set}\n:::{tab-item} One\n${ALERT}\n:::\n::::`,
};
(async () => {
  for (const [name, block] of Object.entries(blocks)) {
    for (const [shape, source] of [["no paragraph above", `<context>\n${block}\n</context>\n\nAfter.\n`],
      ["under a paragraph", `Some text.\n<context>\n${block}\n</context>\n\nAfter.\n`]]) {
      const [h, b] = [(await head.renderMyst(source)).html, (await base.renderMyst(source)).html];
      const inCode = /<pre\b[\s\S]*?After\.[\s\S]*?<\/pre>/u.test(h);
      console.log(`${name}, ${shape}: same page=${h === b} | literal closing tag head=${h.includes("&#x3C;/context>")} base=${b.includes("&#x3C;/context>")} | After. in a code block=${inCode}`);
    }
  }
})();
