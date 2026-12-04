// Round 8: the same, in tight lists. Input of select2.cjs.
"use strict";
const words = (t) => ({ from: { t, o: 0 }, to: { t, o: t.length } });
module.exports = [
  { name: "l-backslash-tight", source: "- some plain words here\\n- two\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-tight-last", source: "- one\n- some plain words here\\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-para-before-list", source: "Intro.\n\nsome plain words here\\n- one\n\nAfter.\n", ...words("plain words") },
  { name: "l-backslash-heading-line", source: "## some plain words here\\n\nAfter.\n", ...words("plain words") },
];
