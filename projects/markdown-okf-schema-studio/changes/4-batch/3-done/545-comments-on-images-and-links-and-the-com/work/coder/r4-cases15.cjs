// Round 4, fifteenth set: a one-line list in a quote, and the first words of an alert.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const words = ["alpha", "bravo"];
module.exports = [
  ["fn-quotelist1", fn("> - alpha bravo"), words],
  ["dl-quotelist1", dl("> - alpha bravo"), words],
  ["dl-alert", dl("> [!NOTE]\n> alpha bravo"), words],
  ["top-quotelist", "Intro.\n\n> - alpha bravo\n>   charlie\n\nAfter.\n", words],
];
