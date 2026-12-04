const L = (...lines) => lines.join("\n") + "\n";
module.exports = [
  ["item", L("Intro.", "", "- lead", '- <img src="a.png">', "- three")],
  ["alertItem", L("Intro.", "", "> [!NOTE]", "> - lead", '> - <img src="a.png">')],
  ["quoteItem", L("Intro.", "", "> - lead", '> - <img src="a.png">')],
  ["noteLt", L("::::{note}", ":::{list-table}", "* - lead", "  - some words", ":::", "::::")],
  ["quoteLt", L("> :::{list-table}", "> * - lead", ">   - some words", "> :::")],
];
