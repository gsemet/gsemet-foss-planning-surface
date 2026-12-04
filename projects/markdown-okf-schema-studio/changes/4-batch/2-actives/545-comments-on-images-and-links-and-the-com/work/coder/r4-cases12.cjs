// Round 4, twelfth set: the nested forms that widen in a later part, at top level.
const top = (body) => `Intro.\n\n${body}\n\nAfter.\n`;
const words = ["alpha", "bravo", "charlie", "delta"];
const piped = "| alpha | bravo |\n| - | - |\n| charlie | delta |";
const bare = "alpha | bravo\n--- | ---\ncharlie | delta";
module.exports = [
  ["quote-piped", top(piped.replace(/^/gm, "> ")), words],
  ["quote-bare", top(bare.replace(/^/gm, "> ")), words],
  ["list-bare", top(`- ${bare.replace(/\n/g, "\n  ")}`), words],
  ["list-heading", top("- ## alpha bravo\n  charlie delta"), words],
  ["quote-heading", top("> ## alpha bravo\n> charlie delta"), words],
];
