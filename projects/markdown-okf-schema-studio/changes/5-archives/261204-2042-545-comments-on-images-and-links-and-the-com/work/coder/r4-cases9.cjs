// Round 4, ninth set: ordinary words in later indented parts, first words included.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const bodies = {
  bare: ["Alpha | Beta\n--- | ---\ncell | more\nsecond | row", ["Alpha", "Beta", "cell", "more", "second", "row"]],
  piped: ["| Alpha | Beta |\n| - | - |\n| cell | more |\n| second | row |", ["Alpha", "Beta", "cell", "more", "second", "row"]],
  list: ["- alpha one\n- second two\n\n1. third three", ["alpha", "one", "second", "two", "third", "three"]],
  quote: ["> alpha one\n> second two", ["alpha", "one", "second", "two"]],
  lines: ["alpha one\nsecond two\\\nthird three", ["alpha", "one", "second", "two", "third", "three"]],
};
module.exports = Object.entries(bodies).flatMap(([name, [body, words]]) => [[`fn-${name}`, fn(body), words], [`dl-${name}`, dl(body), words]]);
