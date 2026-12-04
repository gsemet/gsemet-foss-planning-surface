// Round 4, fourth set: the first word of a later indented paragraph after other blocks and in containers.
const after = (block) => `x[^1]\n\n[^1]: First note.\n\n${block}\n\n    tail words here\n\nAfter.\n`;
module.exports = [
  ["code8", after("        code"), ["tail"]],
  ["math", after("    $$\n    a = b\n    $$"), ["tail"]],
  ["html", after("    <div>raw</div>"), ["tail"]],
  ["rule", after("    ---"), ["tail"]],
  ["heading", after("    ## Head"), ["tail"]],
  ["quote", after("    > said"), ["tail"]],
  ["colon", after("    :::{note}\n    in\n    :::"), ["tail"]],
  ["backtick", after("    ```{note}\n    in\n    ```"), ["tail"]],
  ["table", after("    | H |\n    | - |\n    | z |"), ["tail"]],
  ["table-bare", after("    H | I\n    --- | ---\n    z | y"), ["tail"]],
  ["table-crlf", after("    | H |\n    | - |\n    | z |").replace(/\n/gu, "\r\n"), ["tail"]],
  ["table-head-only", after("    | H |\n    | - |"), ["tail"]],
  ["table-quoted", "x[^1]\n\n> [^1]: First note.\n>\n>     | H |\n>     | - |\n>     | z |\n>\n>     tail words here\n", ["tail"]],
  ["table-in-note", ":::{note}\nx[^1]\n\n[^1]: First note.\n\n    | H |\n    | - |\n    | z |\n\n    tail words here\n:::\n", ["tail"]],
  ["table-noblank", "x[^1]\n\n[^1]: First note.\n\n    | H |\n    | - |\n    | z |\n    tail words here\n", ["tail", "words"]],
  ["table-then-list", after("    | H |\n    | - |\n    | z |").replace("    tail words here", "    - tail words here"), ["tail"]],
  ["table-then-heading", after("    | H |\n    | - |\n    | z |").replace("    tail words here", "    ## tail words here"), ["tail"]],
  ["table-two", after("    | H |\n    | - |\n    | z |").replace("tail words here", "mid\n\n    | K |\n    | - |\n\n    tail words here"), ["tail", "mid"]],
];
