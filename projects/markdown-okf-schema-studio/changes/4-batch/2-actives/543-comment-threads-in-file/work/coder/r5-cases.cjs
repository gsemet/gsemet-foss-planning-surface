// Round 5 cases (A1 hard breaks before a line start, A2 inline constructs in cells and items).
// Same shape as investigator/amend1-cases.cjs.
"use strict";
const S = "<!-- COMMENT:t_probe001:start -->";
const E = "<!-- COMMENT:t_probe001:end -->";

module.exports = [
  // A1: the line before the start ends in a hard break.
  { name: "A1 list spaces", source: "Intro.\n\n- first line  \n- Second item\n", from: "Second",
    alts: [{ name: "before spaces", text: `Intro.\n\n- first line${S}  \n- Second${E} item\n` }] },
  { name: "A1 list backslash", source: "Intro.\n\n- one\\\n- Two words\n", from: "Two",
    alts: [{ name: "before backslash", text: `Intro.\n\n- one${S}\\\n- Two${E} words\n` }] },
  { name: "A1 para spaces", source: "Intro.\n\nFirst line  \nSecond line.\n", from: "Second" },
  { name: "A1 para backslash", source: "Intro.\n\nFirst line\\\nSecond line.\n", from: "Second" },
  { name: "A1 para spaces blank", source: "Intro  \n\nSecond line.\n", from: "Second" },
  { name: "A1 row bare spaces", source: "Intro.\n\nStep | Time  \n--- | ---\nBackend | 120 ms  \nFrontend | 80 ms\n", from: "Frontend" },
  { name: "A1 row bare header backslash", source: "Intro.\n\nStep | Time\\\n--- | ---\nBackend | 120 ms\n", from: "Backend" },
  { name: "A1 list-table cell spaces", source: "Intro.\n\n:::{list-table}\n:header-rows: 1\n\n* - Step\n  - Time\n* - Backend  \n  - 120 ms\n:::\n", from: "120 ms" },
  { name: "A1 note line spaces", source: "Intro.\n\n:::{note} Title\nFirst line.  \nSecond line.\n:::\n", from: "Second" },
  { name: "A1 note title spaces", source: "Intro.\n\n:::{note} My title  \nFirst line.\n:::\n", from: "First" },
  { name: "A1 nested item spaces", source: "Intro.\n\n- Outer  \n  - nested item\n", from: "nested" },
  // A2: inline constructs in a cell or an item.
  { name: "A2 cell code start inside", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x `foobar` y | z |\n", from: "obar", to: "y" },
  { name: "A2 cell code end inside", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x `foobar` y | z |\n", from: "x", to: "foo" },
  { name: "A2 cell code whole", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x `foobar` y | z |\n", from: "foobar" },
  { name: "A2 item role start inside", source: "Intro.\n\n- see {sub}`abc` y\n- other\n", from: "bc", to: "y" },
  { name: "A2 item role whole", source: "Intro.\n\n- see {sub}`abc` y\n- other\n", from: "abc" },
  { name: "A2 item code inside", source: "Intro.\n\n- run `make all` now\n- other\n", from: "all" },
  { name: "A2 cell abbr", source: "Intro.\n\n| A | B |\n| --- | --- |\n| Role {abbr}`HTML (markup)` end | z |\n", from: "HTML" },
  { name: "A2 cell link", source: "Intro.\n\n| A | B |\n| --- | --- |\n| See [the guide](https://example.com/x) now | z |\n", from: "guide" },
  { name: "A2 cell emphasis", source: "Intro.\n\n| A | B |\n| --- | --- |\n| Alpha *beta gamma* delta | z |\n", from: "gamma", to: "delta" },
  { name: "A2 cell math", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x $a+b$ y | z |\n", from: "a+b" },
  { name: "A2 cell math role", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x {math}`a+b` y | z |\n", from: "a+b" },
  { name: "A2 cell image alt", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x ![alt text](a.png) y | z |\n", from: "alt" },
  { name: "A2 cell autolink", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x <https://example.com/x> y | z |\n", from: "example" },
  { name: "A2 cell html", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x <kbd>Ctrl</kbd> y | z |\n", from: "Ctrl" },
  { name: "A2 cell kbd role", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x {kbd}`Ctrl` y | z |\n", from: "Ctrl" },
  { name: "A2 cell strike", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x ~~gone word~~ y | z |\n", from: "word" },
  { name: "A2 cell footnote ref", source: "Intro.\n\n| A | B |\n| --- | --- |\n| x[^1] y | z |\n\n[^1]: Note.\n", from: "y" },
  { name: "A2 cell sub html", source: "Intro.\n\n| A | B |\n| --- | --- |\n| H<sub>2</sub>O y | z |\n", from: "2" },
  { name: "A2 note code inside", source: "Intro.\n\n:::{note} T\nrun `make all` now\n:::\n", from: "all" },
  { name: "A2 para code inside", source: "Intro.\n\nrun `make all` now\n", from: "all" },
];
