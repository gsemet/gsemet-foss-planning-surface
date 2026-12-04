// Round 4, seventeenth set: text that looks like a block marker behind an indented quote marker.
module.exports = [
  ["fn-def", "x[^1]\n\n[^1]: First note.\n\n    > : def words\n", ["def"]],
  ["dl-def", "Term\n: First.\n\n    > : def words\n", ["def"]],
  ["dl-number", "Term\n: First.\n\n    > 2) two words\n    > 2) two words\n", ["two"]],
  ["fn-number", "x[^1]\n\n[^1]: First note.\n\n    > words\n    > 2) two words\n", ["two"]],
  ["quote-def", "> words\n    > : def words\n", ["def"]],
  ["term-def", "Term\n: def words\n    > : def words\n    > 2) two words\n", ["def words", "two"]],
  ["quoted-number", "> quoted words\n    > 2) two words\n", ["two"]],
  ["item-number", "- item words\n\n    > words\n    > 2) two words\n", ["two"]],
];
