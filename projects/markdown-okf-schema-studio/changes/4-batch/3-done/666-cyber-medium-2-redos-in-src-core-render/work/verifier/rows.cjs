// Verifier: each row of the specification's table of scans against one compiled copy of src/.
// Prints time and a digest of the result, so base and head can be compared.
// From the worktree: node --import ./scripts/register-myst-patches.mjs <this file> <compiled out folder>
const path = require("node:path");
const crypto = require("node:crypto");
const src = path.resolve(process.argv[2], "src");
const load = (m) => require(path.join(src, m));
const fmt = load("core/comments/inFileFormat");
const { readThreadSource } = load("core/comments/inFileSource");
const { parseDelimited } = load("core/render/chartInline");
const { listGlobDocuments } = load("core/render/documentGlob");
const { showFrontmatterValues } = load("core/render/frontmatterValues");
const blocks = load("core/render/mystBlockTransforms");
const { htmlTagLines } = load("core/render/mystBoxLines");
const { normalizeContextTagContainers } = load("core/render/mystContextTags");
const toc = load("core/render/mystGridToctree");
const { expandRawHtmlElements } = load("core/render/mystRawHtml");
const { detectMystSyntax } = load("core/render/mystSyntaxDetect");

const at = { start: { line: 1 }, end: { line: 1 } };
const html = (value) => ({ type: "html", value, position: at });
const root = (...children) => ({ type: "root", children });
const times = (n, f) => Array.from({ length: n }, (_, i) => f(i));
const sib = (tag, n) => root(...times(n, () => html(tag)));
const mp = () => ({ type: "root", children: [] });
const none = () => undefined;
const oneFile = (name) => ({ readDirectory: async () => [[name, "file"]], isSymbolicLink: async () => false });
const transform = (tree) => { blocks.normalizeRawDetailsAndKbd(tree, mp, none); return tree.children.map((c) => c.type); };
const toctree = async (value) => {
  const tree = root({ type: "mystDirective", name: "toctree", value, options: {} });
  await toc.expandToctrees(tree, { sourcePath: "x.md", read: none, dependencies: new Set() });
  return tree;
};
const front = (n) => {
  const tree = root({ type: "inlineCode", value: "= this.o" });
  showFrontmatterValues(tree, `---\no:\n  a: "x${" ".repeat(n)}y"\n---\n`, []);
  return tree;
};
const math = (n) => {
  const tree = root({ type: "paragraph", position: at, children: times(n, (i) => ({ type: "inlineMath", value: `a${i}`, position: at })) });
  return detectMystSyntax(tree, times(n, (i) => `$a${i}$`).join(" "));
};
const thread = (n) => {
  const block = fmt.serializeThreadBlock("t_1", false, [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "first" }], "\n");
  return `${"<details>\n\n".repeat(n)}${fmt.markerText("t_1", "start")}passage${fmt.markerText("t_1", "end")}\n\n${block}\n`;
};

const rows = [
  ["8e8f504f <div", 100000, (n) => { const t = root(html("<div ".repeat(n))); expandRawHtmlElements(t); return t; }],
  ["68f9e04e dollar spans", 12000, math],
  ["dd2d5a9d object value", 100000, front],
  ["1b462282 data cell", 100000, (n) => parseDelimited(`a\n${"1".repeat(n)}x\n`, ",")],
  ["6af508da toctree entry", 100000, (n) => toctree(`a${" ".repeat(n)}b`)],
  ["89ad99ea heading spaces", 60000, (n) => toc.firstHeading(`# a${" ".repeat(n)}b\n`)],
  ["eac5676d heading [", 100000, (n) => toc.firstHeading(`# ${"[".repeat(n)}\n`)],
  ["97a21950 context tag", 100000, (n) => { const t = root(html(`<a${" ".repeat(n)}<`)); normalizeContextTagContainers(t); return t; }],
  ["0d104bd1 <a", 60000, (n) => htmlTagLines(root(html("<a ".repeat(n))))],
  ["7cd9013e details head", 100000, (n) => transform(root(html(`<details>${" ".repeat(n)}x`)))],
  ["7cd9013e details whole", 450000, (n) => blocks.rawDetailsBody(`<details>${" ".repeat(n)}x`)],
  ["5e9de338 stars", 30, (n) => listGlobDocuments(oneFile(`${"a".repeat(n)}.md`), `${"*a".repeat(14)}b`, "/p", () => true)],
  ["5e9de338 class", 27, (n) => listGlobDocuments(oneFile(`${"a".repeat(n)}.md`), "[]*(a+)+[b]", "/p", () => true)],
  ["n detailsClose", 20000, (n) => transform(sib("<details>", n))],
  ["n noteWrapped (readThreadSource)", 20000, async (n) => (await readThreadSource(thread(n))).threads.map((t) => t.id ?? t)],
  ["n kbd", 20000, (n) => transform(sib("<kbd>", n))],
  ["n colour span", 20000, (n) => transform(sib('<span style="color:red">', n))],
  ["n div admonition", 40000, (n) => detectMystSyntax(root(html("<div ".repeat(n))), "x")],
];

(async () => {
  await readThreadSource(thread(1)); // loads the parser once, outside every timed row
  for (const [name, size, run] of rows) {
    const started = performance.now();
    const result = await run(size);
    const ms = performance.now() - started;
    const json = JSON.stringify(result, (k, v) => (v instanceof Map ? [...v] : v)) ?? "undefined";
    const digest = crypto.createHash("sha256").update(json).digest("hex").slice(0, 10);
    console.log(`${name} | ${size} | ${ms.toFixed(1)} ms | result ${digest} (${json.length} chars)`);
  }
})();
