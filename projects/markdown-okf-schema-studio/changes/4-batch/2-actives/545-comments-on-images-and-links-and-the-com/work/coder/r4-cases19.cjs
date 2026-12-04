// Round 4, nineteenth set: other forms noted as widening, before deciding what the docs name.
const top = (body) => `Intro.\n\n${body}\n\nAfter.\n`;
module.exports = [
  ["top-math", top("plain words here\n$$\nx = 1\n$$"), ["plain", "words", "here"]],
  ["dl-math", "Term\n: First.\n\n    plain words here\n    $$\n    x = 1\n    $$\n", ["plain", "words", "here"]],
  ["quote-lazy-indented", "> words\n    > : def words\n", ["def", "words"]],
  ["top-list-heading-title", top("- ## Title"), ["Title"]],
  ["quoted-item-heading", top("> - ## Title\n>   alpha words"), ["Title", "alpha"]],
  ["quoted-item-table", top("> - Alpha | Beta\n>   --- | ---\n>   cell | more"), ["cell", "more"]],
  ["number-item-heading", top("1. ## Title\n   alpha words"), ["alpha"]],
];
