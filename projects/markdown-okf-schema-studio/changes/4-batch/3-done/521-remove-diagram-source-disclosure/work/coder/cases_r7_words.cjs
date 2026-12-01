// Coder probe, round 7: start-word forms the engine may read as JSON, YAML or EBNF, with bad and good bodies.
"use strict";
const BODY = {
  json: { bad: ["[1, 2,, ]"], good: ['{"a": 1}'] },
  yaml: { bad: ["\t- : : :", "  x"], good: ["a: 1"] },
  ebnf: { bad: ['a = [ "x" ;'], good: ['a = "x" ;'] },
};
const FORMS = (w) => ({
  plain: [`@start${w}`, `@end${w}`],
  d5: [`@start${w}5`, `@end${w}`],
  c: [`@start${w}c`, `@end${w}`],
  x: [`@start${w}x`, `@end${w}`],
  d2: [`@start${w}2`, `@end${w}`],
  under: [`@start${w}_x`, `@end${w}`],
  dash: [`@start${w}-x`, `@end${w}`],
  dot: [`@start${w}.x`, `@end${w}`],
  paren: [`@start${w}(id=a)`, `@end${w}`],
  name: [`@start${w} name`, `@end${w}`],
  upper: [`@START${w.toUpperCase()}`, `@END${w.toUpperCase()}`],
  mixed: [`@Start${w[0].toUpperCase()}${w.slice(1)}`, `@end${w}`],
  upperSuffix: [`@START${w.toUpperCase()}5`, `@end${w}`],
  backslash: [`\start${w}`, `\end${w}`],
  backslashSuffix: [`\start${w}c`, `\end${w}`],
  space: [`   @start${w}`, `@end${w}`],
  tab: [`\t@start${w}5`, `@end${w}`],
  nbsp: [`\u00a0@start${w}`, `@end${w}`],
  trailing: [`@start${w}   `, `@end${w}`],
  endOther: [`@start${w}5`, `@enduml`],
  noEnd: [`@start${w}c`],
  spaceAfterAt: [`@ start${w}`, `@end${w}`],
  long: [`@start${w}somethinglong`, `@end${w}`],
  digitsOnly: [`@start${w}123`, `@end${w}`],
  other: [`@start${w}${w === "json" ? "yaml" : "json"}`, `@end${w}`],
});
const cases = [];
for (const w of Object.keys(BODY)) for (const [form, [start, end]] of Object.entries(FORMS(w))) for (const kind of ["bad", "good"]) {
  const lines = end ? [start, ...BODY[w][kind], end] : [start, ...BODY[w][kind]];
  cases.push({ name: `${w}|${form}|${kind}`, expect: kind === "bad" ? "error" : "rendered", lines });
}
// Lines before the start word.
for (const w of Object.keys(BODY)) {
  cases.push({ name: `${w}|preambleTheme5|bad`, expect: "error", lines: ["!theme blueprint", `@start${w}5`, ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|commentThen5|bad`, expect: "error", lines: ["' @startuml", `@start${w}5`, ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|titled5|bad`, expect: "error", lines: [`@start${w}5`, "title T", ...BODY[w].bad, `@end${w}`] });
}
module.exports = cases;
