// Round 4, eleventh set: blocks nested in a list or a quote of a later indented part. Every word is
// asked; only those whose range widens are of interest.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const words = ["alpha", "bravo", "charlie", "delta"];
const piped = "| alpha | bravo |\n| - | - |\n| charlie | delta |";
const bare = "alpha | bravo\n--- | ---\ncharlie | delta";
const contents = { piped, bare, para: "alpha bravo\ncharlie delta", heading: "## alpha bravo\ncharlie delta" };
const containers = {
  quote: (c) => c.replace(/^/gm, "> "),
  list: (c) => `- ${c.replace(/\n/g, "\n  ")}`,
  number: (c) => `1. ${c.replace(/\n/g, "\n   ")}`,
  lazyquote: (c) => `> ${c}`,
  lazylist: (c) => `- ${c}`,
  lead: (c) => `echo words\n\n${c}`,
};
module.exports = Object.entries(containers).flatMap(([outer, wrap]) => Object.entries(contents)
  .flatMap(([inner, content]) => [[`fn-${outer}-${inner}`, fn(wrap(content)), words], [`dl-${outer}-${inner}`, dl(wrap(content)), words]]));
