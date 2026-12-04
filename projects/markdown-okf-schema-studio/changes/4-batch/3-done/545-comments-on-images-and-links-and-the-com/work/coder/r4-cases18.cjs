// Round 4, eighteenth set: the source texts the "Known limits" section names for tables, quotes and
// headings that open a list item.
const dl = (body) => `Term\n: First.\n\n${body.replace(/^/gm, "    ")}\n`;
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First.\n\n${body.replace(/^/gm, "    ")}\n`;
const top = (body) => `Intro.\n\n${body}\n\nAfter.\n`;
const table = "| H | I |\n| - | - |\n| y | cell plain words |";
const quoted = "> | H | I |\n> | - | - |\n> | y | cell plain words |";
const bare = "- Alpha | Beta\n  --- | ---\n  cell | more";
const heading = "- ## Title\n  alpha words";
module.exports = [
  ["dl-table", dl(table), ["cell"]],
  ["fn-table", fn(table), ["cell"]],
  ["dl-quoted-table", dl(quoted), ["cell"]],
  ["fn-quoted-table", fn(quoted), ["cell"]],
  ["top-quoted-table", top(quoted), ["cell"]],
  ["dl-item-table", dl(bare), ["cell", "more"]],
  ["fn-item-table", fn(bare), ["cell", "more"]],
  ["top-item-table", top(bare), ["cell", "more"]],
  ["dl-item-heading", dl(heading), ["Title", "alpha"]],
  ["fn-item-heading", fn(heading), ["Title", "alpha"]],
  ["top-item-heading", top(heading), ["Title", "alpha"]],
];
