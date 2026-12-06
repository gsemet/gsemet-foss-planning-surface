// Round 5, A1 alternatives for a trailing backslash or trailing whitespace on the line before a start.
"use strict";
const S = "<!-- COMMENT:t_probe001:start -->";
const E = "<!-- COMMENT:t_probe001:end -->";
module.exports = [
  { name: "B list backslash", source: "Intro.\n\n- one\\\n- Two words\n", from: "Two",
    alts: [
      { name: "before backslash", text: `Intro.\n\n- one${S}\\\n- Two${E} words\n` },
      { name: "indented own line", text: `Intro.\n\n- one\\\n  ${S}\n- Two${E} words\n` },
    ] },
  { name: "B para backslash", source: "Intro.\n\nFirst line\\\nSecond line.\n", from: "Second",
    alts: [{ name: "before backslash", text: `Intro.\n\nFirst line${S}\\\nSecond${E} line.\n` }] },
  { name: "B bare header backslash", source: "Intro.\n\nStep | Time\\\n--- | ---\nBackend | 120 ms\n", from: "Backend",
    alts: [{ name: "before backslash", text: `Intro.\n\nStep | Time${S}\\\n--- | ---\nBackend${E} | 120 ms\n` }] },
  { name: "B list-table backslash", source: "Intro.\n\n:::{list-table}\n* - Backend\\\n  - 120 ms\n:::\n", from: "120 ms",
    alts: [{ name: "before backslash", text: `Intro.\n\n:::{list-table}\n* - Backend${S}\\\n  - 120 ms${E}\n:::\n` }] },
  { name: "B list double backslash", source: "Intro.\n\n- one\\\\\n- Two words\n", from: "Two" },
  { name: "B note line backslash", source: "Intro.\n\n:::{note} T\nFirst line.\\\nSecond line.\n:::\n", from: "Second",
    alts: [{ name: "before backslash", text: `Intro.\n\n:::{note} T\nFirst line.${S}\\\nSecond${E} line.\n:::\n` }] },
  { name: "B title backslash", source: "Intro.\n\n:::{note} My title\\\nFirst line.\n:::\n", from: "First",
    alts: [{ name: "before backslash", text: `Intro.\n\n:::{note} My title${S}\\\nFirst${E} line.\n:::\n` }] },
];
