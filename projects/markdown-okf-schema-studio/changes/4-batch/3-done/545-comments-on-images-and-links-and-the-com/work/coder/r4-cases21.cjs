// Round 4, twenty-first set: the same limits in a footnote's later part.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First.\n\n${body.replace(/^/gm, "    ")}\n`;
module.exports = [
  ["fn-quoted-table-outer", fn("> | H | I |\n> | - | - |\n> | y | cell |"), ["H", "y", "cell"]],
  ["fn-quoted-table-bare", fn("> H | I\n> - | -\n> y | cell"), ["H", "y", "cell"]],
  ["fn-quoted-table-bare-long", fn("> H | I\n> --- | ---\n> y | cell"), ["H", "cell"]],
  ["fn-item-table-header", fn("- Alpha | Beta\n  --- | ---\n  cell | more"), ["Alpha", "cell"]],
  ["fn-item-heading-two", fn("- ## Title\n  alpha bravo\n  charlie delta"), ["Title", "alpha", "charlie"]],
  ["fn-item-heading-blank", fn("- ## Title\n\n  alpha bravo"), ["Title", "alpha"]],
];
