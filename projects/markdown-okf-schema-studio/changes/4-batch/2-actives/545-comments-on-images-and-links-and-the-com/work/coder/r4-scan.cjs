// The raw-copy scan and the plain reader's code blocks of the named cases of r4-cases.cjs.
// Run from the worktree root: node <this> <name filter>
const path = require("path");
const root = process.cwd();
const req = (p) => require(path.join(root, "out", p));
const { scanSource } = req("src/core/mapping/rawCopyScan.js");
const MarkdownIt = require(path.join(root, "node_modules/markdown-it"));
const filter = new RegExp(process.argv[2]);
for (const [name, source] of require("./r4-cases.cjs")) {
  if (!filter.test(name)) continue;
  const scan = scanSource(source);
  console.log(`## ${name}`);
  scan.lines.forEach((l, i) => console.log(i, l.kind, l.para, JSON.stringify(source.slice(l.start, l.end)), l.textFrom, l.textTo, l.chain.map((c) => c.node.kind + "@" + c.node.firstLine).join(">")));
  console.log(new MarkdownIt({ html: true }).parse(source, {}).filter((t) => t.type === "code_block").map((t) => JSON.stringify(t.map)).join(" "));
}
