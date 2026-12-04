// Round 4, second set: a bare table (no outer pipes) and a paragraph after a table in a later part.
module.exports = [
  ["top-bare", "H | I\n- | -\ny | cell plain words\n", ["plain", "H"]],
  ["top-bare-3", "H | I\n--- | ---\ny | cell plain words\n", ["plain", "H"]],
  ["fn-bare-3", "x[^1]\n\n[^1]: First note.\n\n    H | I\n    --- | ---\n    y | cell plain words\n", ["plain", "H"]],
  ["fn-pipes-1dash", "x[^1]\n\n[^1]: First note.\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n", ["plain", "H"]],
  ["fn-then-noblank", "x[^1]\n\n[^1]: First note.\n\n    tail words here\n", ["tail"]],
  ["fn-then-list", "x[^1]\n\n[^1]: First note.\n\n    - one\n\n    tail words here\n", ["tail"]],
  ["fn-then-table", "x[^1]\n\n[^1]: First note.\n\n    | H | I |\n    | - | - |\n    | y | z |\n\n    tail words here\n\nAfter.\n", ["tail", "words"]],
  ["fn-then-table-near", "x[^1]\n\n[^1]: First note.\n\n  | H | I |\n  | - | - |\n  | y | z |\n\n    tail words here\n\nAfter.\n", ["tail", "words"]],
];
