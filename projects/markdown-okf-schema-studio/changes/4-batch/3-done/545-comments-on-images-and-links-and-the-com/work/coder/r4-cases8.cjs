// Round 4, eighth set: what still widens, the same on the base.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body}\n`;
module.exports = [
  ["bare-second-row", "Intro.\n\nHead | Other\n--- | ---\ncell | more\nsecond | row\n\nAfter.\n", ["second", "row"]],
  ["math-after-text", "Intro.\n\nplain words here\n$$\na\n$$\n\nAfter.\n", ["words"]],
  ["not-table", "Intro.\n\nHead | Other\n- | -\n\nAfter.\n", ["Head", "Other"]],
  ["target-after", "Intro.\n\nplain words\n(tgt)=\n# Head\n\nAfter.\n", ["words"]],
  ["percent-after", "Intro.\n\nplain words\n% note\n\nAfter.\n", ["words"]],
  ["def-after", "Intro[^1].\n\nplain words\n[^1]: n here\n\nAfter.\n", ["words"]],
  ["fn-cell-img", fn("    | H | I |\n    | - | - |\n    | y | see ![a](a.png) now |"), ["see", "now"]],
  ["fn-cell-url", fn("    | H | I |\n    | - | - |\n    | y | see https://example.com/x now |"), ["see", "example", "now"]],
  ["fn-list-img", fn("    - see ![a](a.png) now\n    - other"), ["see", "now"]],
  ["fn-quote-url", fn("    > see https://example.com/x now"), ["example"]],
];
