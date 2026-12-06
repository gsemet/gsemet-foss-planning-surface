// Round 4: real selections of the first word of a block in a later part, for the verifier's select.cjs probe.
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const word = (name, source, text) => ({ name, source, from: { t: text, o: 0 }, to: { t: text, o: text.length } });
module.exports = [
  word("top-alert", "Intro.\n\nFirst text.\n\n> [!NOTE]\n> alpha bravo\n", "alpha"),
  word("dl-alert", dl("> [!NOTE]\n> alpha bravo"), "alpha"),
  word("dl-bare", dl("Alpha | Beta\n--- | ---\ncell | more"), "cell"),
  word("dl-heading", dl("> ## alpha bravo"), "alpha"),
  word("dl-wrapped", dl("- alpha bravo\n  charlie delta"), "charlie"),
];
