const N = "\n";
const L = (...lines) => lines.join(N) + N;
const lt = (cell) => L(":::{list-table}", "* - words", "  - B", "* - D", cell, ":::");
module.exports = [
  ["lt", lt('  - <img src="a.png">'),
    lt('  - <img src="a.png">]]'),
    lt('  - <img src="a.png">\n    ]]'),
    lt('  - [[<img src="a.png">]]'),
    lt('  - [[<img src="a.png">\n    ]]')],
  ["lt-mid", L(":::{list-table}", "* - A", '  - <img src="a.png">', "* - words", "  - B", ":::"),
    L(":::{list-table}", "* - A", '  - <img src="a.png">]]', "* - words", "  - B", ":::"),
    L(":::{list-table}", "* - A", '  - <img src="a.png">', "    ]]", "* - words", "  - B", ":::")],
];
