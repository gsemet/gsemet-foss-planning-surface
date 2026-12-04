// Round 4, twenty-second set: the list-item table in a definition's later part (header too), in a
// note, and a heading in a note's list item, to word the docs exactly.
const dl = (body) => `Term\n: First.\n\n${body.replace(/^/gm, "    ")}\n`;
const note = (body) => `:::{note}\n${body}\n:::\n`;
const bare = "- Alpha | Beta\n  --- | ---\n  cell | more";
module.exports = [
  ["dl-item-table-header", dl(bare), ["Alpha", "Beta", "cell", "more"]],
  ["note-item-table", note(bare), ["Alpha", "cell"]],
  ["note-item-heading", note("- ## Title\n  alpha bravo"), ["Title", "alpha"]],
  ["note-math", note("plain words\n$$\nx\n$$"), ["plain", "words"]],
];
