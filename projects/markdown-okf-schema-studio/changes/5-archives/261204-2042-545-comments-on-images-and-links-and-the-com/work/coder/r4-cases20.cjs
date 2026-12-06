// Round 4, twentieth set: how far the table and heading limits of a list item reach, so the docs
// name them exactly.
const top = (body) => `Intro.\n\n${body}\n\nAfter.\n`;
const dl = (body) => `Term\n: First.\n\n${body.replace(/^/gm, "    ")}\n`;
module.exports = [
  ["item-table-header", top("- Alpha | Beta\n  --- | ---\n  cell | more"), ["Alpha", "Beta"]],
  ["item-table-later", top("- words\n\n  Alpha | Beta\n  --- | ---\n  cell | more"), ["words", "Alpha", "cell", "more"]],
  ["item-table-outer", top("- | Alpha | Beta |\n  | --- | --- |\n  | cell | more |"), ["Alpha", "cell", "more"]],
  ["item-table-under-words", top("- words\n  Alpha | Beta\n  --- | ---\n  cell | more"), ["words", "cell", "more"]],
  ["item-heading-later", top("- words\n\n  ## Title\n  alpha bravo"), ["Title", "alpha"]],
  ["item-heading-blank", top("- ## Title\n\n  alpha bravo"), ["Title", "alpha"]],
  ["item-heading-two", top("- ## Title\n  alpha bravo\n  charlie delta"), ["alpha", "charlie"]],
  ["quoted-table-outer-later", dl("> | H | I |\n> | - | - |\n> | y | cell |"), ["H", "y", "cell"]],
  ["quoted-table-bare-later", dl("> H | I\n> - | -\n> y | cell"), ["H", "cell"]],
  ["plain-quote-later", dl("> alpha bravo"), ["alpha", "bravo"]],
];
