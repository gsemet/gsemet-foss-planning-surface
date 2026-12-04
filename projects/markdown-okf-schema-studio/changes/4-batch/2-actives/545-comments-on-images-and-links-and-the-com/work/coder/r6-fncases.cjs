// Round 6: footnote first-line selections where main highlighted nothing.
"use strict";
module.exports = [
  ["a", "x[^2]\n\n[^2]: First note\n\n\n\n\nAfter.\n", "First"],
  ["b", "x[^2]\n\n[^2]: First note.\n\nAfter.\n", "First"],
  ["c", "x[^2]\n\n[^2]: First note.\n", "First"],
  ["d", "x[^2] y.\n\n[^2]: First note.\n\nAfter.\n", "note."],
];
