const L = (...lines) => lines.join("\n") + "\n";
module.exports = [
  ["ltQuote-words", L("> :::{list-table}", "> * - lead", ">   - some words", "> :::"),
    L("> :::{list-table}", "> * - lead", ">   - some words]]", "> :::"),
    L("> :::{list-table}", "> * - lead", ">   - some [[words]]", "> :::")],
  ["ltNote-url", L("::::{note}", ":::{list-table}", "* - lead", "  - https://e.org/x", ":::", "::::"),
    L("::::{note}", ":::{list-table}", "* - lead", "  - https://e.org/x]]", ":::", "::::")],
  ["alertItem-img", L("> [!NOTE]", "> - lead", '> - <img src="a.png">'),
    L("> [!NOTE]", "> - lead", '> - <img src="a.png">]]'),
    L("> [!NOTE]", "> - lead", '> - <img src="a.png">', ">   ]]"),
    L("> [!NOTE]", "> - [[lead", '> - <img src="a.png">]]')],
];
