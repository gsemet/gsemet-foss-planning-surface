// Round 4, third set: the first word of a paragraph after a block that takes no marker at its end.
module.exports = [
  ["top-after-table", "| H |\n| - |\n| z |\n\ntail words here\n", ["tail"]],
  ["top-after-fence", "```\ncode\n```\n\ntail words here\n", ["tail"]],
  ["fn-after-table", "x[^1]\n\n[^1]: First note.\n\n    | H |\n    | - |\n    | z |\n\n    tail words here\n", ["tail"]],
  ["fn-after-fence", "x[^1]\n\n[^1]: First note.\n\n    ```\n    code\n    ```\n\n    tail words here\n", ["tail"]],
  ["fn-after-fence-near", "x[^1]\n\n[^1]: First note.\n\n  ```\n  code\n  ```\n\n    tail words here\n", ["tail"]],
  ["fn-first-fence", "x[^1]\n\n[^1]: ```\n    code\n    ```\n\n    tail words here\n", ["tail"]],
  ["dl-after-table", "Term\n: First.\n\n    | H |\n    | - |\n    | z |\n\n    tail words here\n", ["tail"]],
];
