// CR-524 Verifier cases, one set per claim, written from the changed DIAG-032 text.
// A case: {name, lines, form?, files?, eol?, expect?: {state, msg, says}, must?: [code points the page
// must hold before "start"], absent?: [code points the page must not hold]}. No expect: information.
"use strict";
const path = require("node:path");
const NL = String.fromCharCode(10);
const ch = (cp) => String.fromCharCode(cp);
const U = (cp) => "U+" + cp.toString(16).toUpperCase().padStart(4, "0");

const BADJ = "{ \"a\": ";
const BADE = "a = [ \"x\" ;";
const BADY = ["\t- : : :", "  x"];
const BODY = {
  badJson: ["@startjson", BADJ, "@endjson"],
  json: ["@startjson", "[ \"wjsonvalue\" ]", "@endjson"],
  seq: ["@startuml", "Alice -> Bob: wseqhello", "@enduml"],
  badYaml: ["@startyaml", ...BADY, "@endyaml"],
  yaml: ["@startyaml", "wyamlkey: 1", "@endyaml"],
  badEbnf: ["@startebnf", BADE, "@endebnf"],
  ebnf: ["@startebnf", "wrule = \"x\", { \"y\" } ;", "@endebnf"],
};
const WANT = {
  badJson: { state: "error", msg: "json" },
  badYaml: { state: "error", msg: "yaml" },
  badEbnf: { state: "error", msg: "ebnf" },
  json: { state: "rendered", msg: "none", says: "wjsonvalue" },
  yaml: { state: "rendered", msg: "none", says: "wyamlkey" },
  seq: { state: "rendered", msg: "none", says: "wseqhello" },
  ebnf: { state: "rendered", msg: "none", says: "wrule" },
};
const BANNER = { state: "error", msg: "banner" };

const pre = (prefix, body) => [prefix + body[0], ...body.slice(1)];
// Where the start line sits: the start of the block, under a ' comment, under a /' '/ comment of several lines.
const AT = {
  "at block start": (p, b) => pre(p, b),
  "under ' comment": (p, b) => ["' a comment", ...pre(p, b)],
  "under /' '/ comment": (p, b) => ["/'", "a comment", "'/", ...pre(p, b)],
};
const UNDER = ["under ' comment", "under /' '/ comment"];
const FOUR = [0x2003, 0x3000, 0xfeff, 0x202f];

// ---- claim 3: forms and characters after which the engine draws the banner
const neg = [];
for (const [form, from] of [["\\startX", "\\start"], ["@START", "@START"], ["@ start", "@ start"]]) {
  for (const body of ["badJson", "seq", "badEbnf", "badYaml", "json"]) {
    for (const [where, put] of Object.entries(AT)) {
      const lines = put("", [BODY[body][0].replace("@start", from), ...BODY[body].slice(1)]);
      neg.push({ name: `${form} ${body} ${where}`, lines, expect: BANNER });
    }
  }
}
for (const cp of [0x200b, 0x85]) {
  for (const body of ["badJson", "seq", "badEbnf", "badYaml"]) {
    for (const [where, put] of Object.entries(AT)) {
      neg.push({ name: `${U(cp)} ${body} ${where}`, lines: put(ch(cp), BODY[body]), expect: BANNER, must: [cp] });
    }
  }
  neg.push({ name: `${U(cp)} badJson after a blank line at block start`, lines: ["", ...pre(ch(cp), BODY.badJson)], expect: BANNER, must: [cp] });
}
for (const form of ["plantuml", "{uml}", "{plantuml}"]) {
  for (const body of ["badJson", "seq", "badEbnf"]) {
    for (const [where, put] of Object.entries(AT)) {
      neg.push({ name: `typed U+0000 ${form} ${body} ${where}`, form, lines: put(ch(0), BODY[body]), expect: BANNER, must: [0xfffd], absent: [0] });
    }
  }
}
for (const cp of FOUR) {
  for (const body of ["badJson", "seq", "badYaml", "badEbnf"]) {
    for (const where of UNDER) {
      neg.push({ name: `${U(cp)} ${body} ${where}`, lines: AT[where](ch(cp), BODY[body]), expect: BANNER, must: [cp] });
    }
  }
  neg.push({ name: `${U(cp)} badJson under comment and blank line, spaces before`, lines: ["' a comment", "", ...pre("  " + ch(cp), BODY.badJson)], expect: BANNER, must: [cp] });
  neg.push({ name: `${U(cp)} badJson under comment, spaces after`, lines: ["' a comment", ...pre(ch(cp) + "  ", BODY.badJson)], expect: BANNER, must: [cp] });
  neg.push({ name: `${U(cp)} badJson under a comment that itself follows the same character`, lines: [ch(cp) + "' a comment", ...pre(ch(cp), BODY.badJson)], expect: BANNER, must: [cp] });
}
// The same characters from a .puml file (the row does not limit itself to fenced blocks).
for (const form of ["puml:{uml}", "puml:{plantuml}"]) {
  for (const cp of [0x200b, 0x85]) {
    for (const where of ["at block start", "under ' comment"]) {
      neg.push({ name: `${U(cp)} ${form} badJson ${where}`, form, lines: AT[where](ch(cp), BODY.badJson), expect: BANNER, must: [cp] });
    }
  }
  for (const cp of FOUR) {
    neg.push({ name: `${U(cp)} ${form} badJson under ' comment`, form, lines: AT["under ' comment"](ch(cp), BODY.badJson), expect: BANNER, must: [cp] });
  }
  neg.push({ name: `\\start ${form} badJson`, form, lines: ["\\startjson", BADJ, "@endjson"], expect: BANNER });
  neg.push({ name: `@START ${form} badJson`, form, lines: ["@STARTjson", BADJ, "@endjson"], expect: BANNER });
  neg.push({ name: `@ start ${form} badJson`, form, lines: ["@ startjson", BADJ, "@endjson"], expect: BANNER });
}

// ---- claim 4: U+0001..U+0020 and the no-break space begin a start line
const chars = [];
const reach = (cp) => (cp === 13 ? 10 : cp);
for (const cp of [...Array.from({ length: 32 }, (_, i) => i + 1), 0xa0]) {
  for (const [where, put] of Object.entries(AT)) {
    chars.push({ name: `${U(cp)} badJson ${where}`, lines: put(ch(cp), BODY.badJson), expect: WANT.badJson, must: [reach(cp)] });
  }
  for (const where of ["at block start", "under ' comment"]) {
    chars.push({ name: `${U(cp)} seq ${where}`, lines: AT[where](ch(cp), BODY.seq), expect: WANT.seq, must: [reach(cp)] });
  }
}
const allBelow = Array.from({ length: 32 }, (_, i) => i + 1).filter((cp) => cp !== 10 && cp !== 13);
for (const body of ["badJson", "badYaml", "badEbnf", "seq", "json", "yaml", "ebnf"]) {
  chars.push({ name: `all of U+0001..U+0020 (no CR, LF) and U+00A0 together, ${body} under ' comment`, lines: AT["under ' comment"](allBelow.map(ch).join("") + ch(0xa0), BODY[body]), expect: WANT[body], must: [...allBelow, 0xa0] });
}
for (const cp of [1, 8, 11, 12, 28, 31, 0xa0]) {
  for (const body of ["badYaml", "badEbnf"]) {
    chars.push({ name: `${U(cp)} ${body} under ' comment`, lines: AT["under ' comment"](ch(cp), BODY[body]), expect: WANT[body], must: [cp] });
  }
  chars.push({ name: `${U(cp)} {uml} body badJson under ' comment`, form: "{uml}", lines: AT["under ' comment"](ch(cp), BODY.badJson), expect: WANT.badJson, must: [cp] });
  chars.push({ name: `${U(cp)} .puml badJson under ' comment`, form: "puml:{uml}", lines: AT["under ' comment"](ch(cp), BODY.badJson), expect: WANT.badJson, must: [cp] });
}
// Characters the row does not name: does the engine read a start line after one? (information)
for (const cp of [0x7f, 0x80, 0x84, 0x86, 0x9f, 0xad, 0x1680, 0x180e, 0x2000, 0x2007, 0x2009, 0x200a, 0x200c, 0x200d, 0x2028, 0x2029, 0x205f, 0x2060, 0xfffd]) {
  chars.push({ name: `unnamed ${U(cp)} badJson under ' comment`, lines: AT["under ' comment"](ch(cp), BODY.badJson), must: [cp] });
}

// ---- claim 5: the four characters at the very start of the block, alone and after other white space
const WHITE = [
  ["alone", ""], ["after a space", " "], ["after a tab", "\t"], ["after a blank line", NL],
  ["after blank lines with spaces and tab", NL + "   " + NL + "\t" + NL], ["after U+00A0", ch(0xa0)],
  ["after U+000B U+000C", ch(11) + ch(12)], ["after U+2028 U+2029", ch(0x2028) + ch(0x2029)],
  ["after U+1680 U+2007 U+2009 U+205F", ch(0x1680) + ch(0x2007) + ch(0x2009) + ch(0x205f)],
  ["after CR", ch(13)],
];
const trim = [];
for (const cp of FOUR) {
  for (const [label, white] of WHITE) {
    for (const body of ["seq", "badJson", "badYaml", "badEbnf"]) {
      trim.push({ name: `${U(cp)} ${label}, ${body}`, lines: pre(white + ch(cp), BODY[body]), expect: WANT[body], must: [cp] });
    }
  }
  for (const body of ["json", "yaml", "ebnf"]) {
    trim.push({ name: `${U(cp)} alone, valid ${body}`, lines: pre(ch(cp), BODY[body]), expect: WANT[body], must: [cp] });
    trim.push({ name: `${U(cp)} after a blank line, valid ${body}`, lines: ["", ...pre(ch(cp), BODY[body])], expect: WANT[body], must: [cp] });
  }
  for (const body of ["seq", "badJson", "badYaml", "badEbnf"]) {
    trim.push({ name: `${U(cp)} then spaces and U+00A0, ${body}`, lines: pre(ch(cp) + "  " + ch(0xa0), BODY[body]), expect: WANT[body], must: [cp] });
    trim.push({ name: `${U(cp)} on its own line before the start line, ${body}`, lines: [ch(cp), ...BODY[body]], expect: WANT[body], must: [cp] });
  }
}
for (const body of ["seq", "json", "yaml", "ebnf", "badJson", "badYaml", "badEbnf"]) {
  trim.push({ name: `all four together and white space, ${body}`, lines: pre(" " + FOUR.map(ch).join(" \t") + " ", BODY[body]), expect: WANT[body], must: FOUR });
}
trim.push({ name: "U+3000 @startjson5 bad data", lines: [ch(0x3000) + "@startjson5", BADJ, "@endjson"], expect: WANT.badJson, must: [0x3000] });
trim.push({ name: "U+2003 @startEBNF123 bad rule", lines: [ch(0x2003) + "@startEBNF123", BADE, "@endebnf"], expect: WANT.badEbnf, must: [0x2003] });
for (const form of ["{uml}", "{plantuml}", "puml:{uml}", "puml:{plantuml}"]) {
  for (const cp of FOUR) {
    // A U+FEFF at the very start of a file may be taken as a byte order mark before the page: no must there.
    const must = form.startsWith("puml") && cp === 0xfeff ? [] : [cp];
    for (const body of ["seq", "badJson", "badYaml", "badEbnf"]) {
      trim.push({ name: `${U(cp)} ${form} at block start, ${body}`, form, lines: pre(ch(cp), BODY[body]), expect: WANT[body], must });
    }
    trim.push({ name: `${U(cp)} ${form} after a blank line, badJson`, form, lines: ["", ...pre(ch(cp), BODY.badJson)], expect: WANT.badJson, must: [cp] });
    trim.push({ name: `${U(cp)} ${form} after a blank line, seq`, form, lines: ["", ...pre(ch(cp), BODY.seq)], expect: WANT.seq, must: [cp] });
  }
}
// Not covered by the row's words: for the note only.
trim.push({ name: "edge: U+0085 then U+3000, badJson", lines: pre(ch(0x85) + ch(0x3000), BODY.badJson), must: [0x85, 0x3000] });
trim.push({ name: "edge: U+001C then U+3000, badJson", lines: pre(ch(0x1c) + ch(0x3000), BODY.badJson), must: [0x1c, 0x3000] });
trim.push({ name: "edge: U+200B then U+3000, badJson", lines: pre(ch(0x200b) + ch(0x3000), BODY.badJson), must: [0x200b, 0x3000] });
trim.push({ name: "edge: U+3000 then U+200B, badJson", lines: pre(ch(0x3000) + ch(0x200b), BODY.badJson), must: [0x200b] });
trim.push({ name: "edge: U+0001 then U+3000, badJson", lines: pre(ch(1) + ch(0x3000), BODY.badJson), must: [1, 0x3000] });

// ---- claim 6: U+0000 before @start in a .puml file
const nul = [];
const Z = ch(0);
const NULS = [
  ["at the file start", (b) => pre(Z, b)],
  ["three at the file start", (b) => pre(Z + Z + Z, b)],
  ["under ' comment", (b) => ["' a comment", ...pre(Z, b)]],
  ["under /' '/ comment", (b) => ["/'", "a comment", "'/", ...pre(Z, b)]],
  ["after a blank line", (b) => ["", ...pre(Z, b)]],
  ["on its own line before the start line", (b) => [Z, ...b]],
  ["at the file start before a comment and between spaces under it", (b) => [Z + "' a comment", ...pre(" " + Z + " ", b)]],
  ["at the file start and under comment", (b) => [Z + "' a comment", ...pre(Z, b)]],
];
for (const form of ["puml:{uml}", "puml:{plantuml}"]) {
  for (const [where, put] of NULS) {
    nul.push({ name: `${form} U+0000 ${where}, badJson`, form, lines: put(BODY.badJson), expect: WANT.badJson, absent: [0, 0xfffd] });
  }
  for (const where of ["at the file start", "under ' comment"]) {
    const put = NULS.find((n) => n[0] === where)[1];
    for (const body of ["seq", "json", "badYaml", "badEbnf", "yaml", "ebnf"]) {
      nul.push({ name: `${form} U+0000 ${where}, ${body}`, form, lines: put(BODY[body]), expect: WANT[body], absent: [0, 0xfffd] });
    }
    nul.push({ name: `${form} CRLF file, U+0000 ${where}, badJson`, form, eol: "\r\n", lines: put(BODY.badJson), expect: WANT.badJson, absent: [0, 0xfffd] });
    nul.push({ name: `${form} U+0000 ${where}, @startjson5 bad data`, form, lines: put(["@startjson5", BADJ, "@endjson"]), expect: WANT.badJson, absent: [0, 0xfffd] });
  }
}
// The same two places in a fenced block, side by side with the file rows.
nul.push({ name: "contrast: fenced U+0000 at block start, badJson", lines: pre(Z, BODY.badJson), expect: BANNER, must: [0xfffd], absent: [0] });
nul.push({ name: "contrast: fenced U+0000 under comment, badJson", lines: ["' a comment", ...pre(Z, BODY.badJson)], expect: BANNER, must: [0xfffd], absent: [0] });

// ---- the rest of the rewritten start-line row (claim 3's cell, claim 7's "forms it names")
const kind = [];
for (const [start, body, want] of [
  ["@startjson", BADJ, WANT.badJson], ["@startJSON5", BADJ, WANT.badJson], ["@startjson_x", BADJ, WANT.badJson], ["@startjsonyaml", BADJ, WANT.badJson],
  ["@startJson", BADJ, WANT.badJson], ["@startjson(id=a)", BADJ, WANT.badJson],
  ["@startebnf", BADE, WANT.badEbnf], ["@startEBNF123", BADE, WANT.badEbnf],
  ["@startyaml", BADY.join(NL), WANT.badYaml], ["@startYAML", BADY.join(NL), WANT.badYaml], ["@startyaml5", BADY.join(NL), WANT.badYaml],
]) {
  const end = "@end" + start.slice(6).toLowerCase().replace(/[^a-z].*$/u, "").replace("jsonyaml", "json");
  const lines = [start, ...body.split(NL)];
  kind.push({ name: `${start} with @end`, lines: [...lines, end], expect: want });
  kind.push({ name: `${start} without @end`, lines, expect: want });
}
kind.push({ name: "start line inside a /' '/ comment: @startjson, bad data after it", lines: ["/'", "@startjson", "'/", BADJ, "@endjson"], expect: WANT.badJson });
kind.push({ name: "start line inside a /' '/ comment: @startebnf, bad rule after it", lines: ["/'", "@startebnf", "'/", BADE, "@endebnf"], expect: WANT.badEbnf });
kind.push({ name: "start line inside a /' '/ comment: @startyaml, bad data after it", lines: ["/'", "@startyaml", "'/", ...BADY, "@endyaml"], expect: WANT.badYaml });
kind.push({ name: "information: commented @startuml before bad @startjson", lines: ["/'", "@startuml", "'/", ...BODY.badJson] });
kind.push({ name: "information: commented @startjson before sequence", lines: ["/'", "@startjson", "'/", ...BODY.seq] });
kind.push({ name: "information: one-line /' '/ comment before @startjson on one line", lines: ["/' c '/ @startjson", BADJ, "@endjson"] });
kind.push({ name: "information: ' @startjson comment line then bad sequence", lines: ["' @startjson", "@startuml", "this is not plantuml (((", "@enduml"] });

// ---- claim 7: includes. The 27 forms of the earlier record (case definitions read from it, results rerun here).
const first = path.resolve(__dirname, "../../../../3-done/521-remove-diagram-source-disclosure/work/verifier");
const a = require(path.join(first, "cases.cjs")).gaps.filter((c) => /^g1/u.test(c.name));
const b = require(path.join(first, "cases-gaps2.cjs"));
const inc27 = [...a, ...b.include, ...b.include2].map((c) => ({ name: c.name, lines: c.lines, files: c.files, show: true }));

const file = (name, ...l) => ({ [name]: [...l, ""].join(NL) });
const wholeJ = ["@startjson", BADJ, "@endjson"];
const wholeY = ["@startyaml", ...BADY, "@endyaml"];
const wholeE = ["@startebnf", BADE, "@endebnf"];
const more = [];
const add = (name, lines, files, extra = {}) => more.push({ name, lines, files, show: true, ...extra });
// A local .puml with data that fails, with and without a start line in the including block.
for (const [k, whole] of [["json", wholeJ], ["yaml", wholeY], ["ebnf", wholeE]]) {
  const f = file(`x-${k}.puml`, ...whole);
  add(`x1 ${k} no start line in the block`, [`!include x-${k}.puml`], f);
  add(`x2 ${k} no start line, comment first`, ["' a comment", `!include x-${k}.puml`], f);
  add(`x3 ${k} no start line, theme first`, ["!theme cyborg", `!include x-${k}.puml`], f);
  add(`x4 ${k} no start line, include_once`, [`!include_once x-${k}.puml`], f);
  add(`x5 ${k} no start line, include_many`, [`!include_many x-${k}.puml`], f);
  add(`x6 ${k} no start line, !0 selector`, [`!include x-${k}.puml!0`], f);
  add(`x7 ${k} in startuml, !0 selector`, ["@startuml", `!include x-${k}.puml!0`, "@enduml"], f);
  add(`x8 ${k} in startuml, include_once`, ["@startuml", `!include_once x-${k}.puml`, "@enduml"], f);
  add(`x9 ${k} nested include in startuml`, ["@startuml", `!include x-nest-${k}.puml`, "@enduml"], { ...f, ...file(`x-nest-${k}.puml`, `!include x-${k}.puml`) });
  add(`x10 ${k} nested include, no start line`, [`!include x-nest-${k}.puml`], { ...f, ...file(`x-nest-${k}.puml`, `!include x-${k}.puml`) });
  add(`x11 ${k} end and restart inside startuml`, ["@startuml", `!include x-re-${k}.puml`, `@end${k}`], file(`x-re-${k}.puml`, "@enduml", whole[0], ...whole.slice(1, -1)));
  add(`x12 ${k} before an empty uml block`, [`!include x-${k}.puml`, "@startuml", "@enduml"], f);
  add(`x13 ${k} .puml diagram file that includes it, in startuml`, ["@startuml", `!include x-${k}.puml`, "@enduml"], f, { form: "puml:{uml}" });
  add(`x14 ${k} .puml diagram file that includes it, no start line`, [`!include x-${k}.puml`], f, { form: "puml:{plantuml}" });
}
add("x15 own startyaml, bad yaml data from include", ["@startyaml", "!include x-dy.puml", "@endyaml"], file("x-dy.puml", ...BADY));
add("x16 own startebnf, bad rule from include", ["@startebnf", "!include x-de.puml", "@endebnf"], file("x-de.puml", BADE));
add("x17 own startjson, data from a nested include", ["@startjson", "!include x-dj2.puml", "@endjson"], { ...file("x-dj2.puml", "!include x-dj.puml"), ...file("x-dj.puml", BADJ) });
add("x18 own startjson5, data from include_once", ["@startjson5", "!include_once x-dj.puml", "@endjson"], file("x-dj.puml", BADJ));
add("x19 own startjson, data from includesub", ["@startjson", "!includesub x-ds.puml!P", "@endjson"], file("x-ds.puml", "!startsub P", BADJ, "!endsub"));
add("x20 own startuml, include of a file with block id, !P", ["@startuml", "!include x-id.puml!P", "@enduml"], file("x-id.puml", "@startuml(id=P)", ...wholeJ, "@enduml"));
add("x21 no start line, include of a file with block id, !P", ["!include x-id2.puml!P"], file("x-id2.puml", "@startjson(id=P)", BADJ, "@endjson"));
add("x22 include with head only, data and end from the block", ["!include x-hj.puml", BADJ], file("x-hj.puml", "@startjson"));
add("x23 startjson head from include, then startuml block", ["!include x-hj.puml", BADJ, "@endjson", "@startuml", "@enduml"], file("x-hj.puml", "@startjson"));
add("x24 own startuml head from include, data json", ["!include x-hu.puml", BADJ, "@endjson"], file("x-hu.puml", "@startuml"));
add("x25 missing include inside startjson", ["@startjson", "!include absent.puml", "@endjson"], {});

// The case definitions of the 27 forms share file names: one content each (the harness checks it).
// Controls for the two include forms that end rendered: the same block with a failing include, a good one and none.
const goodJ = ["@startjson", '{ "a": 1 }', "@endjson"];
const files2 = { ...file("ctl-bad.puml", ...wholeJ), ...file("ctl-good.puml", ...goodJ) };
const ctl = [
  ["i2 shape, failing include after @enduml", ["@startuml", "@enduml", "!include ctl-bad.puml"]],
  ["i2 shape, good include after @enduml", ["@startuml", "@enduml", "!include ctl-good.puml"]],
  ["i2 shape, no include", ["@startuml", "@enduml"]],
  ["j2 shape, failing whole JSON file inside @startyaml", ["@startyaml", "!include ctl-bad.puml", "@endyaml"]],
  ["j2 shape, good whole JSON file inside @startyaml", ["@startyaml", "!include ctl-good.puml", "@endyaml"]],
].map(([name, lines]) => ({ name, lines, files: files2, show: true, img: true }));
// More forms: lines after a first diagram, and an include before or after a block of another kind.
const files3 = { ...files2, ...file("ctl-bady.puml", ...wholeY), ...file("ctl-bade.puml", ...wholeE) };
const out = (name, lines) => ({ name, lines, files: files3, show: true, img: true });
const ctl2 = [
  out("comment line after @enduml, no include", ["@startuml", "@enduml", "' a comment"]),
  out("plain words after @enduml, no include", ["@startuml", "@enduml", "plain words"]),
];
for (const [bad, f] of [["json", "ctl-bad.puml"], ["yaml", "ctl-bady.puml"], ["ebnf", "ctl-bade.puml"]]) {
  for (const [own, block] of [["uml", ["@startuml", "A -> B", "@enduml"]], ["json", ["@startjson", "{ \"k\": 1 }", "@endjson"]], ["yaml", ["@startyaml", "k: v", "@endyaml"]], ["ebnf", ["@startebnf", "x = \"y\";", "@endebnf"]]]) {
    ctl2.push(out(`failing ${bad} include before an own ${own} block`, [`!include ${f}`, ...block]));
    ctl2.push(out(`failing ${bad} include after an own ${own} block`, [...block, `!include ${f}`]));
    ctl2.push(out(`failing ${bad} include only, own ${own} start line inside a comment`, ["/'", block[0], "'/", `!include ${f}`]));
  }
}
module.exports = { neg, chars, trim, nul, kind, inc27, more, ctl, ctl2 };
