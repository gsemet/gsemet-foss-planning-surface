// Round 5, A3: the start marker on its own line before an untitled note or alert (the skill's form).
"use strict";
const S = "<!-- COMMENT:t_probe001:start -->";
const E = "<!-- COMMENT:t_probe001:end -->";
module.exports = [
  { name: "C note own line", source: "Intro.\n\n:::{note}\nFirst line of note.\n:::\n", from: "First",
    alts: [
      { name: "own line before", text: `Intro.\n\n${S}\n:::{note}\nFirst${E} line of note.\n:::\n` },
      { name: "after the opening (wrong)", text: `Intro.\n\n:::{note}${S}\nFirst${E} line of note.\n:::\n` },
    ] },
  { name: "C alert own line", source: "Intro.\n\n> [!NOTE]\n> Alert body text.\n", from: "Alert",
    alts: [
      { name: "own line before", text: `Intro.\n\n${S}\n> [!NOTE]\n> Alert${E} body text.\n` },
      { name: "after the opening (wrong)", text: `Intro.\n\n> [!NOTE]${S}\n> Alert${E} body text.\n` },
    ] },
  { name: "C note after list own line", source: "- Second item\n\n:::{note}\nFreeze the schema.\n:::\n", from: "Freeze",
    alts: [{ name: "own line before", text: `- Second item\n\n${S}\n:::{note}\nFreeze${E} the schema.\n:::\n` }] },
];
