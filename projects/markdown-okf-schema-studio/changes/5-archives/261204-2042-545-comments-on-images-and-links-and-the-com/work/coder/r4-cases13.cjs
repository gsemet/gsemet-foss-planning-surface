// Round 4, thirteenth set: a heading or a table in a quote of a later part, alone.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const words = ["alpha", "bravo", "charlie", "delta"];
const bodies = {
  heading: "> ## alpha bravo",
  headinggap: "> ## alpha bravo\n>\n> charlie delta",
  piped: "> | alpha | bravo |\n> | - | - |\n> | charlie | delta |",
};
module.exports = Object.entries(bodies).flatMap(([name, body]) => [[`fn-${name}`, fn(body), words], [`dl-${name}`, dl(body), words]]);
