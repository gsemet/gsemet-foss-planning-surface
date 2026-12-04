// Round 4, fourteenth set: deeper nestings in a later part, and an alert, an admonition.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const words = ["alpha", "bravo", "charlie", "delta"];
const bodies = {
  twoquotes: "> > alpha bravo\n> > charlie delta",
  quotelist: "> - alpha bravo\n>   charlie delta",
  listquote: "- > alpha bravo\n  > charlie delta",
  nestedlist: "- alpha\n  - bravo charlie\n    delta",
  task: "- [ ] alpha bravo\n- [x] charlie delta",
  loose: "- alpha bravo\n\n  charlie delta",
  emphasis: "- *alpha* **bravo**\n  `charlie` [delta](a.md)",
  alert: "> [!NOTE]\n> alpha bravo\n> charlie delta",
  note: ":::{note}\nalpha bravo\ncharlie delta\n:::",
  deflist: "alpha\n: bravo charlie\n  delta",
  headingalone: "## alpha bravo\ncharlie delta",
};
module.exports = Object.entries(bodies).flatMap(([name, body]) => [[`fn-${name}`, fn(body), words], [`dl-${name}`, dl(body), words]]);
