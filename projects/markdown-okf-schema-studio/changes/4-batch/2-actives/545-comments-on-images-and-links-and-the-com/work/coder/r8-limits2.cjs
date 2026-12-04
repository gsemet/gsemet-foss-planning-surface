// Round 8: how wide the two limits are. Input of select2.cjs.
"use strict";
const words = (t) => ({ from: { t, o: 0 }, to: { t, o: t.length } });
const table = "    | A | B |\n    | - | - |\n    | cell words | y |";
module.exports = [
  { name: "l-deflist-table", source: `Term\n: First.\n\n${table}\n\nAfter.\n`, ...words("cell words") },
  { name: "l-backslash-first-line", source: "Intro.\n\nsome plain words here\nand a last line\\\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-eof", source: "Intro.\n\nsome plain words here\\\n", ...words("plain words") },
  { name: "l-backslash-item", source: "- some plain words here\\\n\n- two\n", ...words("plain words") },
  { name: "l-backslash-quote-div", source: "Intro.\n\n> some plain words here\\\n> <div>raw</div>\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-note-div", source: "Intro.\n\n:::{note}\nsome plain words here\\\n<div>raw</div>\n:::\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-blank-div", source: "Intro.\n\nsome plain words here\\\n\n<div>raw</div>\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-heading", source: "Intro.\n\nsome plain words here\\\n# Title\n\nAfter.\n", ...words("plain words") },
];
