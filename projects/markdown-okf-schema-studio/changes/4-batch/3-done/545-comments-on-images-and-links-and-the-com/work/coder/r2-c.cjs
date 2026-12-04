// Plain words in the containers whose image or URL variants widened in r2-b.cjs.
const run = require("./r2-harness.cjs");
const L = (...lines) => lines.join("\n") + "\n";
run([
  ["ltQuote-words", L("Intro.", "", "> :::{list-table}", "> * - lead", ">   - some words", "> :::", "", "After."), "some", "words"],
  ["ltQuote-words-colon4", L("Intro.", "", "::::{note}", ":::{list-table}", "* - lead", "  - some words", ":::", "::::", "", "After."), "some", "words"],
  ["ltQuote-oneword", L("Intro.", "", "> :::{list-table}", "> * - lead", ">   - some words", "> :::", "", "After."), "words"],
  ["ltNote-url-full", L("Intro.", "", "::::{note}", ":::{list-table}", "* - lead", "  - see https://e.org/x", ":::", "::::", "", "After."), "see", "https://e.org/x"],
  ["alertItem-words", L("> [!NOTE]", "> - lead", "> - some words", "", "After."), "lead", "words"],
  ["alertItem-img2", L("Intro.", "", "> [!NOTE]", "> - lead", '> - <img src="a.png">', "", "After."), "lead", "img#0|after"],
  ["alertItem-img3", L("Intro.", "", "> [!NOTE]", "> Body.", ">", "> - lead", '> - <img src="a.png">', "> - three", "", "After."), "lead", "img#0|after"],
]);
