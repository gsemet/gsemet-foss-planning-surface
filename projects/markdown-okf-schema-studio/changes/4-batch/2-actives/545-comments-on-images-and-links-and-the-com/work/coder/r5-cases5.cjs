// Round 5: the selections the new tests post.
"use strict";
const x = "x[^1]\n\n[^1]: First note.\n\n";
const term = "Term\n: First text.\n\n";
module.exports = [
  ["alert", `${x}    > Someone wrote:\n    > > [!NOTE]\n    > > Check the load.\n`, [["Check", "Check"]]],
  ["term", `${term}    > > : alpha\n`, [["Term", "Term"], ["alpha", "alpha"]]],
  ["ordered", "1.  item one\n\n    > > : alpha\n", [["alpha", "alpha"], ["one", "one"]]],
  ["dl-math", `${term}    alpha plain words\n    $$\n    x = 1\n    $$\n`, [["words", "words"]]],
  ["dl-setext", `${term}    alpha plain words\n    ---\n`, [["words", "words"]]],
  ["fn-math", `${x}    alpha plain words\n    $$\n    x = 1\n    $$\n`, [["words", "words"], ["plain", "words"]]],
  ["fn-math1", `${x}    alpha plain words\n    $$x = 1$$\n`, [["words", "words"]]],
  ["fn-quote", `${x}    > alpha plain words\n    > $$\n    > x = 1\n    > $$\n`, [["words", "words"]]],
  ["dl-two", `${term}    alpha plain\n    bravo words\n    $$\n    x = 1\n    $$\n`, [["words", "words"], ["alpha", "alpha"]]],
  ["fn-under", `${x}    - ## alpha bravo\n      charlie delta\n`, [["charlie", "charlie"], ["delta", "delta"]]],
  ["dl-under", `${term}    - ## alpha bravo\n      charlie delta\n`, [["delta", "delta"]]],
  ["top-under", "- ## alpha bravo\n  charlie delta\n", [["charlie", "charlie"]]],
  ["plus", `${x}    > - +++\n`, [["note.", "+++"]]],
  ["kept", "x[^2]\n\n[^2]: First note\n    >- alpha\n    (tgt)=\n\nAfter.\n", [["note", "alpha"]]],
  ["badge", "x[^2]\n\n[^2]: First note\n\n    -|\n\nAfter.\n", [["note", "-|"]]],
];
