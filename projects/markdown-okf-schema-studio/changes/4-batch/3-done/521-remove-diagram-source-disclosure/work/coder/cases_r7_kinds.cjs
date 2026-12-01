// Coder probe, round 7: what each start kind draws for a body it cannot read (the neighbours of the
// kind-dependent messages), plain and suffixed. expect is left unset: the texts tell.
"use strict";
const KINDS = ["hcl", "regex", "chart", "files", "chronology", "packetdiag", "packet", "board", "git", "wire", "nwdiag", "salt", "mindmap", "wbs", "gantt", "dot", "ditaa", "latex", "math", "def", "creole", "flow", "bpm", "sprites", "chen", "project", "uml"];
const BAD = ["{ [ ,, ]] ((( = = ;", "-> -> ->"];
const cases = [];
for (const k of KINDS) for (const suffix of ["", "5"]) cases.push({ name: `${k}${suffix}|bad`, lines: [`@start${k}${suffix}`, ...BAD, `@end${k}`] });
cases.push({ name: "hcl|bad2", lines: ["@starthcl", "a = {", "@endhcl"] });
cases.push({ name: "hcl|bad3", lines: ["@starthcl", "= = =", "@endhcl"] });
cases.push({ name: "hcl|good", lines: ["@starthcl", 'a = "x"', "@endhcl"] });
module.exports = cases;
