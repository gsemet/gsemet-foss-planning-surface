// Round 4, fifth set: a row without a pipe at the top level, and what the page shows for the odd forms.
module.exports = [
  ["top-noblank", "| H |\n| - |\n| z |\ntail words here\n", ["tail", "words"]],
  ["fn-after-fence-near", "x[^1]\n\n[^1]: First note.\n\n  ```\n  code\n  ```\n\n    tail words here\n", ["tail"]],
];
