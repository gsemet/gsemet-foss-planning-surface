const L = (...lines) => lines.join("\n") + "\n";
const lt = (...cell) => L(":::{list-table}", "* - words", "  - B", "* - D", ...cell, ":::");
module.exports = [
  ["base", lt('  - <img src="a.png">')],
  ["end", lt('  - <img src="a.png"><!-- COMMENT:t_1:end -->')],
  ["endline", lt('  - <img src="a.png">', "    <!-- COMMENT:t_1:end -->")],
  ["both", lt('  - <!-- COMMENT:t_1:start --><img src="a.png"><!-- COMMENT:t_1:end -->')],
  ["item", L("- <img src=\"a.png\">", "- three")],
];
