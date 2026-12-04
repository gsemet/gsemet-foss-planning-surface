// Round 4, sixteenth set: the cases the new tests are made of.
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
module.exports = [
  ["dl-bare", dl("Alpha | Beta\n--- | ---\ncell | more"), ["cell"]],
  ["dl-alert", dl("> [!NOTE]\n> alpha bravo"), ["alpha"]],
  ["dl-wrapped", dl("- alpha bravo\n  charlie delta"), ["bravo", "charlie"]],
  ["dl-heading", dl("> ## alpha bravo"), ["alpha"]],
  ["dl-list", dl("> - alpha bravo"), ["alpha"]],
  ["fn-heading", fn("> ## alpha bravo"), ["alpha"]],
  ["fn-list", fn("> - alpha bravo"), ["alpha"]],
];
