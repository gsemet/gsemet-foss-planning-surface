// Coder probe, round 7: every start-word form, with the state the engine's picture calls for (an error
// picture is "error", a drawn diagram "rendered"), checked against the drawn texts in the log.
"use strict";
const MSG = { json: "Your data does not sound like JSON data", yaml: "Your data does not sound like YAML data", ebnf: "Syntax error!" };
const BODY = {
  json: { bad: ["[1, 2,, ]"], good: ['{"a": 1}'] },
  yaml: { bad: ["\t- : : :", "  x"], good: ["a: 1"] },
  ebnf: { bad: ['a = [ "x" ;'], good: ['a = "x" ;'] },
};
// [start line, end line, true when the engine does not read it as a start line (it draws the banner)]
const FORMS = (w) => {
  const W = w.toUpperCase();
  return {
    plain: [`@start${w}`, `@end${w}`], d5: [`@start${w}5`, `@end${w}`], c: [`@start${w}c`, `@end${w}`],
    x: [`@start${w}x`, `@end${w}`], d2: [`@start${w}2`, `@end${w}`], under: [`@start${w}_x`, `@end${w}`],
    dash: [`@start${w}-x`, `@end${w}`], dot: [`@start${w}.x`, `@end${w}`], paren: [`@start${w}(id=a)`, `@end${w}`],
    name: [`@start${w} name`, `@end${w}`], long: [`@start${w}somethinglong`, `@end${w}`], digits: [`@start${w}123`, `@end${w}`],
    other: [`@start${w}${w === "json" ? "yaml" : "json"}`, `@end${w}`],
    kindUpper: [`@start${W}`, `@end${w}`], kindMixed5: [`@start${W[0]}${w.slice(1)}5`, `@end${w}`], kindUpperC: [`@start${W}c`, `@end${w}`],
    space: [`   @start${w}`, `@end${w}`], tab5: [`\t@start${w}5`, `@end${w}`], nbsp: [`\u00a0@start${w}`, `@end${w}`],
    ff: [`\f@start${w}c`, `@end${w}`], vt: [`\v@start${w}`, `@end${w}`], ctrl1: [`\u0001@start${w}`, `@end${w}`], ctrl1f: [`\u001f@start${w}x`, `@end${w}`],
    trailing: [`@start${w}   `, `@end${w}`], endOther: [`@start${w}5`, "@enduml"], noEnd: [`@start${w}c`, null],
    // Not start lines: the engine draws the banner over the whole source.
    upper: [`@START${W}`, `@END${W}`, true], upperSuffix: [`@START${W}5`, `@end${w}`, true], mixedAt: [`@Start${W[0]}${w.slice(1)}`, `@end${w}`, true],
    backslash: [`\start${w}`, `\end${w}`, true], backslashSuffix: [`\start${w}c`, `\end${w}`, true], spaceAfterAt: [`@ start${w}`, `@end${w}`, true],
    emsp: [`\u2003@start${w}5`, `@end${w}`, true], ideo: [`\u3000@start${w}`, `@end${w}`, true], zwsp: [`\u200b@start${w}`, `@end${w}`, true],
    nel: [`\u0085@start${w}`, `@end${w}`, true], nnbsp: [`\u202f@start${w}c`, `@end${w}`, true],
  };
};
const cases = [];
for (const w of Object.keys(BODY)) {
  for (const [form, [start, end, notStart]] of Object.entries(FORMS(w))) for (const kind of ["bad", "good"]) {
    // The not-start forms are drawn by the engine with a line it cannot read first ("x" makes sure).
    const lines = [...(notStart ? ["x"] : []), start, ...BODY[w][kind], ...(end ? [end] : [])].slice(notStart ? 1 : 0);
    cases.push({ name: `${w}|${form}|${kind}`, expect: notStart || kind === "bad" ? "error" : "rendered", lines });
  }
  // Lines before and around a suffixed start word.
  cases.push({ name: `${w}|theme-before-5|bad`, expect: "error", lines: ["!theme blueprint", `@start${w}5`, ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|comment-before-5|bad`, expect: "error", lines: ["' @startuml", `@start${w}5`, ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|blockcomment-before-c|bad`, expect: "error", lines: ["/' @startuml '/", `@start${w}c`, ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|nbsp-after-theme-c|bad`, expect: "error", lines: ["!theme blueprint", `\u00a0@start${w}c`, ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|title-5|bad`, expect: "error", lines: [`@start${w}5`, "title T", ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|style-bg-x|bad`, expect: "error", lines: [`@start${w}x`, "<style>", "document { BackGroundColor #EEEEFF }", "</style>", ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|uml-first-then-5|bad`, expect: "error", lines: ["@startuml", "Alice -> -> Bob", "@enduml", `@start${w}5`, ...BODY[w].bad, `@end${w}`] });
  cases.push({ name: `${w}|kind-first-5-then-uml|bad`, expect: "error", lines: [`@start${w}5`, ...BODY[w].bad, `@end${w}`, "@startuml", "a -> b", "@enduml"] });
  // Drawn diagrams under suffixed start words that write their kind's message: they stay rendered.
  const drawnWithMessage = {
    json: [[`@startjson5`, JSON.stringify({ a: MSG.json }), "@endjson"], [`@startjsonc`, `title ${MSG.json}`, '{"a": 1}', "@endjson"], ["@startJSON5", JSON.stringify([MSG.json]), "@endjson"]],
    yaml: [["@startyaml5", `a: ${MSG.yaml}`, "@endyaml"], ["@startyamlx", `title ${MSG.yaml}`, "a: 1", "@endyaml"]],
    ebnf: [["@startebnf2", `a = "${MSG.ebnf}" ;`, "@endebnf"], ["@startebnfx", `title ${MSG.ebnf}`, 'a = "x" ;', "@endebnf"]],
  };
  drawnWithMessage[w].forEach((lines, i) => cases.push({ name: `${w}|drawn-with-message-${i}`, expect: "rendered", lines }));
  // A suffixed start word of another kind with the message: the message does not count for it.
  cases.push({ name: `${w}|other-kind-writes-message`, expect: "rendered", lines: ["@startsalt5", "{", MSG[w], "}", "@endsalt"] });
}
// Kinds whose suffixed start word draws its own picture: still rendered when good, error when bad.
cases.push({ name: "uml5|good", expect: "rendered", lines: ["@startuml5", "Alice -> Bob", "@enduml"] });
cases.push({ name: "uml5|bad", expect: "error", lines: ["@startuml5", "Alice -> -> Bob", "@enduml"] });
cases.push({ name: "mindmap2|good", expect: "rendered", lines: ["@startmindmap2", "* root", "** leaf", "@endmindmap"] });
cases.push({ name: "math5|unsupported", expect: "error", lines: ["@startmath5", "x^2", "@endmath"] });
cases.push({ name: "hcl5|unsupported", expect: "error", lines: ["@starthcl5", 'a = "x"', "@endhcl"] });
cases.push({ name: "regex2|bad", expect: "error", lines: ["@startregex2", "((a", "@endregex"] });
module.exports = cases;
