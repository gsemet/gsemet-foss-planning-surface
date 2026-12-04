// Round 4, tenth set: first body words under a delimiter row, in a table or shown as text.
const fn = (body) => `x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n${body.replace(/^/gm, "    ")}\n`;
const dl = (body) => `Term\n: First text.\n\n${body.replace(/^/gm, "    ")}\n`;
const quoted = (body) => body.replace(/^/gm, "> ");
const bodies = {
  bare: ["Alpha | Beta\n--- | ---\ncell | more", ["cell", "more"]],
  shown: ["Alpha | Beta\n--- | --- | ---\ncell here", ["cell", "here"]],
  listrow: ["Alpha | Beta\n- | -\ncell here", ["cell", "here"]],
  quotedbare: [quoted("Alpha | Beta\n--- | ---\ncell | more"), ["cell", "more"]],
  listed: ["- Alpha | Beta\n  --- | ---\n  cell | more", ["cell", "more"]],
  colon: ["Alpha | Beta\n:-- | --:\ncell | more", ["cell", "more"]],
};
module.exports = Object.entries(bodies).flatMap(([name, [body, words]]) => [[`fn-${name}`, fn(body), words], [`dl-${name}`, dl(body), words]]);
