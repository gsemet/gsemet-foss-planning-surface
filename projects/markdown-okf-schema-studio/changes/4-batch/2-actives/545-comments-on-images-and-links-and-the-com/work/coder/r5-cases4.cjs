// Round 5: the Copy as Markdown that returned nothing in the worktree, and the same chip elsewhere.
"use strict";
module.exports = [
  ["comment-word", "Term\n: First text.\n\n    --- | ---\n          <span>alpha</span>\n          <!-- c -->\n        -|\n\nAfter.\n", [["comment", "comment"]]],
  ["plain-chip", "alpha\n<!-- c -->\nbravo\n\nAfter.\n", [["comment", "comment"]]],
  ["inline-chip", "alpha <!-- c --> bravo\n\nAfter.\n", [["comment", "comment"]]],
];
