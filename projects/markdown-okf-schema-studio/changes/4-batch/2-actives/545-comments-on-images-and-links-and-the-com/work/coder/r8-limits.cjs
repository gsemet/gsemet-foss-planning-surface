// Round 8: the two limits also on main that the Verifier found unnamed. Input of select2.cjs.
"use strict";
const words = (t) => ({ from: { t, o: 0 }, to: { t, o: t.length } });
const table = "    | A | B |\n    | - | - |\n    | cell words | y |";
module.exports = [
  { name: "l-footnote-table", source: `x[^1]\n\n[^1]: First.\n\n${table}\n\nAfter.\n`, ...words("cell words") },
  { name: "l-footnote-table-header", source: `x[^1]\n\n[^1]: First.\n\n    | head words | B |\n    | - | - |\n    | c | y |\n\nAfter.\n`, ...words("head words") },
  { name: "l-footnote-later-para", source: "x[^1]\n\n[^1]: First.\n\n    some later words\n\nAfter.\n", ...words("later") },
  { name: "l-backslash-div", source: "Intro.\n\nsome plain words here\\\n<div>raw</div>\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-hr", source: "Intro.\n\nsome plain words here\\\n<hr>\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-end", source: "Intro.\n\nsome plain words here\\\n\nAfter.\n", ...words("plain words") },
  { name: "l-div-no-backslash", source: "Intro.\n\nsome plain words here\n<div>raw</div>\n\nAfter.\n", ...words("plain words") },
];
