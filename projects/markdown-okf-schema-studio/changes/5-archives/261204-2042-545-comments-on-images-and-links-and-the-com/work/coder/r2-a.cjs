// From the worktree, after `just compile`:
//   node --import ./scripts/register-myst-patches.mjs <this file>
const run = require("./r2-harness.cjs");
const N = "\n", B = String.fromCharCode(92);
const L = (...lines) => lines.join(N) + N;
const I = '<img src="a.png">';
const LT = (cell, open = ":::{list-table}", close = ":::") => L("Intro.", "", open, "* - words here", "  - B", "* - D", "  - " + cell, close, "", "After.");
run([
  ["lt-img", LT(I), "words", "img#0|after"],
  ["lt-img-backtick", LT(I, "```{list-table}", "```"), "words", "img#0|after"],
  ["lt-img-start", LT(I), "img#0|before", "After"],
  ["lt-img-mid", L("Intro.", "", ":::{list-table}", "* - A", "  - " + I, "* - words here", "  - B", ":::", "", "After."), "Intro", "img#0|after"],
  ["lt-img-first", L("Intro.", "", ":::{list-table}", "* - " + I, "  - B words", ":::", "", "After."), "Intro", "img#0|after"],
  ["lt-md", LT("![alt](a.png)"), "words", "img#0|after"],
  ["lt-url", LT("https://e.org/x"), "words", "https://e.org/x"],
  ["pipe-img", L("Intro.", "", "| A | B |", "| --- | --- |", "| words | " + I + " |"), "words", "img#0|after"],
  ["item-img", L("Intro words.", "", "- one", "- " + I, "- three"), "one", "img#0|after"],
  ["item-img-loose", L("Intro words.", "", "- one", "", "- " + I, "", "- three"), "one", "img#0|after"],
  ["note-img", L("Intro words.", "", ":::{note}", I, ":::", "", "After."), "Intro", "img#0|after"],
  ["note-img-item", L("Intro words.", "", ":::{note}", "- one", "- " + I, ":::", "", "After."), "one", "img#0|after"],
  ["note-md", L("Intro words.", "", ":::{note}", "![alt](a.png)", ":::", "", "After."), "Intro", "img#0|after"],
  ["note-url", L("Intro words.", "", ":::{note}", "https://e.org/x", ":::", "", "After."), "Intro", "https://e.org/x"],
  ["bsLt-row", L("Intro.", "", ":::{list-table}", "* - x", "  - y" + B, "* - two words", "  - z", ":::"), "two", "words"],
  ["bsLt-secondWord", L("Intro.", "", ":::{list-table}", "* - x", "  - y" + B, "* - two words", "  - z", ":::"), "words"],
  ["bsLt-other", L("Intro.", "", ":::{list-table}", "* - x", "  - y" + B, "* - two words", "  - z zed", ":::"), "zed"],
  ["bsLt-cell", L("Intro.", "", ":::{list-table}", "* - y" + B, "  - two words", "* - c", "  - d", ":::"), "two", "words"],
  ["underscoreUrl", L("See ab_https://e.org/x now."), "https://e.org/x"],
  ["laterHeading", "x[^1]\n\n[^1]: First words.\n\n    ## Head title\n\nAfter.\n", "title"],
]);
