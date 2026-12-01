// Coder probe, round 7: the case of the kind word, the blank characters the engine skips before @start,
// and drawn diagrams under suffixed start words. expect is left unset: the texts tell.
"use strict";
const BAD = { json: ["[1, 2,, ]"], yaml: ["\t- : : :", "  x"], ebnf: ['a = [ "x" ;'] };
const cases = [];
const blanks = { ff: "\f", vt: "\v", emsp: "\u2003", ideo: "\u3000", zwsp: "\u200b", bom: "\ufeff", nel: "\u0085", lsep: "\u2028", nnbsp: "\u202f", ctrl1: "\u0001", ctrl1f: "\u001f" };
for (const w of Object.keys(BAD)) {
  const W = w.toUpperCase();
  for (const [n, start] of Object.entries({ kindUpper: `@start${W}`, kindMixed: `@start${W[0]}${w.slice(1)}5`, kindUpperSuffix: `@start${W}c` })) cases.push({ name: `${w}|${n}|bad`, lines: [start, ...BAD[w], `@end${w}`] });
  for (const [n, ch] of Object.entries(blanks)) cases.push({ name: `${w}|lead-${n}|bad`, lines: [`${ch}@start${w}`, ...BAD[w], `@end${w}`] });
  // A start line after a non-start line that names the kind (the engine reads the first @start line only).
  cases.push({ name: `${w}|twoStarts-umlFirst|bad`, lines: ["@startuml", ...BAD[w], "@enduml", `@start${w}5`, ...BAD[w], `@end${w}`] });
  cases.push({ name: `${w}|twoStarts-kindFirst|bad`, lines: [`@start${w}5`, ...BAD[w], `@end${w}`, "@startuml", "a -> b", "@enduml"] });
}
module.exports = cases;
