// Extra cases for probe-planner.cjs: containers nested in another with the % line inside the outer one, and line forms.
"use strict";
const T = "| Head one | Head two |\n| --- | --- |\n| Cell alpha | Cell beta |\n";
const q = (s) => s.split("\n").map((l) => (l ? "> " + l : l)).join("\n");
const P = "placed", R = "refused";
module.exports = [
  [P, "table in a note, % inside the note", `:::{note}\n${T}% c\n:::\n`, "alpha"],
  [P, "table in a quote, % after >", q(`${T}% c\n`), "alpha"],
  [P, "table in a list item, % indented", `- item\n\n  ${T.trimEnd().split("\n").join("\n  ")}\n  % c\n`, "alpha"],
  [P, "definition list in a note, % inside the note", `:::{note}\nTerm\n: Alpha words.\n% c\n:::\n`, "words"],
  [P, "quote in a quote, % after the outer >", `> > Alpha words.\n> % c\n`, "words"],
  [P, "note in a quote, % after >", q(`:::{note}\nAlpha words.\n:::\n% c\n`), "words"],
  [P, "note in a note, % inside the outer note", `::::{note}\n:::{note}\nAlpha words.\n:::\n% c\n::::\n`, "words"],
  [P, "quote in a note, % inside the note", `:::{note}\n> Alpha words.\n% c\n:::\n`, "words"],
  [R, "paragraph, % without space", `Alpha words here.\n% c\n%d\n`, "words"],
  [R, "paragraph, two % lines", `Alpha words here.\n% c\n% c again\n`, "words"],
  [R, "paragraph, CRLF", `Alpha words here.\r\n% c\r\n`, "words"],
];
