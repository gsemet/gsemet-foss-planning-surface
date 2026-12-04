// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file>
// Positions MyST keeps on the nodes of footnotes and definition lists.
const root = process.cwd().replace(/\\/g, "/");
const { loadEngine, MYST_PARSE_OPTIONS } = require(`${root}/out/src/core/render/mystEngine.js`);

const CASES = {
  footnote: "x[^1]\n\n[^1]: First words.\n\n    Second plain words here\n    more words\n",
  quoteFootnote: "x[^1]\n\n> [^1]: First.\n>\n>     Second plain words here\n",
  deflist: "Term\n: First.\n\n    Second plain words here\n    more words\n",
  noteDeflist: "# T\n\n:::{note}\nTerm\n: First.\n\n    Second plain words here\n:::\n",
  gridDeflist: "::::{grid}\n:::{grid-item}\nTerm\n: First.\n\n    Second plain words here\n:::\n::::\n",
  field: ":name: First.\n\n    Second plain words here\n",
};

const show = (node, depth) => {
  const at = node.position ? `${node.position.start?.line}-${node.position.end?.line}` : "-";
  const value = typeof node.value === "string" ? ` ${JSON.stringify(node.value.slice(0, 60))}` : "";
  console.log(`${"  ".repeat(depth)}${node.type}${node.name ? `:${node.name}` : ""} ${at}${value}`);
  for (const child of node.children ?? []) show(child, depth + 1);
};

(async () => {
  const engine = await loadEngine();
  for (const [name, source] of Object.entries(CASES)) {
    console.log(`\n=== ${name} ${JSON.stringify(source)}`);
    show(engine.mystParse(source, MYST_PARSE_OPTIONS), 0);
  }
})();
