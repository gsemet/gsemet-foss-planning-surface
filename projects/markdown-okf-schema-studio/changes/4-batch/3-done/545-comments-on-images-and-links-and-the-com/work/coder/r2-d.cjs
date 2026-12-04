// Plain words in directives nested in a quote or a note: which of them widen.
const run = require("./r2-harness.cjs");
const L = (...lines) => lines.join("\n") + "\n";
run([
  ["quoteNote", L("Intro.", "", "> :::{note}", "> some words here", "> :::", "", "After."), "words"],
  ["noteInNote", L("Intro.", "", "::::{note}", ":::{tip}", "some words here", ":::", "::::", "", "After."), "words"],
  ["tableInNote", L("Intro.", "", "::::{note}", ":::{table} T", "| a |", "| - |", "| some words |", ":::", "::::", "", "After."), "words"],
  ["ltInColonDropdownBacktick", L("Intro.", "", "````{note}", "```{list-table}", "* - lead", "  - some words", "```", "````", "", "After."), "words"],
  ["ltTop", L("Intro.", "", ":::{list-table}", "* - lead", "  - some words", ":::", "", "After."), "words"],
]);
