/**
 * CR-525 corpus: the sources of the probe, each with the state the preview page is expected to end
 * in and the specification entries it covers (the `spec` tags). Built from SwRS DIAG-032 (S8 rows
 * and Known issues) at commit e9223d00, the engine fixture and the Chromium test's sources.
 *
 * Groups:
 * - "fail": the engine is expected to answer with an error picture (C-fail);
 * - "drawn": the engine is expected to draw the diagram (C-drawn);
 * - "twin": a drawn source written to imitate one error picture (R2/R3 refuter, kept apart);
 * - "r3": a drawn source that tries to write a candidate mark into the SVG (R3, kept apart).
 */
import * as fs from "node:fs";
import * as path from "node:path";

import { transformSync } from "esbuild";

export type Kind = "banner" | "unsupported" | "json" | "yaml" | "ebnf";
export type Group = "fail" | "drawn" | "twin" | "r3";
export type State = "error" | "rendered";

export interface Case {
  id: string;
  group: Group;
  /** The state the spec (DIAG-032) or the construction of the case expects of today's page. */
  expect: State | "any";
  /** Failed cases: the error picture expected. */
  kind?: Kind;
  /** Drawn cases: true when the drawn picture is expected to write an engine message. */
  writes?: boolean;
  spec: string[];
  lines: string[];
  /** A `.puml` file drawn with `{uml} <file>` instead of a fenced block. */
  file?: string;
  /** Include cases: the text of each included file when the picture was drawn. */
  included?: Record<string, string>;
  /** Twins: the failed case whose picture the twin imitates. */
  twinOf?: string;
}

export const BANNER_MSG = "[From textarea (line 3) ]";
export const UNSUP_MSG = "Diagram not supported by this release of PlantUML Sorry, but the following directive";
export const JSON_MSG = "Your data does not sound like JSON data";
export const YAML_MSG = "Your data does not sound like YAML data";
export const EBNF_MSG = "Syntax error!";
const MESSAGES: Record<Kind, string> = { banner: BANNER_MSG, unsupported: UNSUP_MSG, json: JSON_MSG, yaml: YAML_MSG, ebnf: EBNF_MSG };
const KINDS: readonly Kind[] = ["banner", "unsupported", "json", "yaml", "ebnf"];

const uml = (...lines: string[]): string[] => ["@startuml", ...lines, "@enduml"];
const ebnf = (...lines: string[]): string[] => ["@startebnf", ...lines, "@endebnf"];
const json = (...lines: string[]): string[] => ["@startjson", ...lines, "@endjson"];
const yaml = (...lines: string[]): string[] => ["@startyaml", ...lines, "@endyaml"];
const BAD_JSON = "[1, 2,, ]";
const BAD_YAML = ["\t- : : :", "  x"];
const BAD_EBNF = 'a = [ "x" ;';
const BAD_UML = "Alice -> -> Bob";
const STYLE_BACKGROUND = ["<style>", "document { BackGroundColor #EEEEFF }", "</style>"];

/** One failing source of each kind: `inside` lines go after the start line, `before` lines before it. */
function failing(kind: Kind, inside: string[] = [], before: string[] = [], startRest = "", after: string[] = []): string[] {
  const start = { banner: "@startuml", unsupported: "@startmath", json: "@startjson", yaml: "@startyaml", ebnf: "@startebnf" }[kind];
  const data = { banner: [BAD_UML], unsupported: ["(((("], json: [BAD_JSON], yaml: BAD_YAML, ebnf: [BAD_EBNF] }[kind];
  return [...before, start + startRest, ...inside, ...data, start.replace("@start", "@end"), ...after];
}

const cases: Case[] = [];
function add(entry: Case): void {
  if (cases.some((other) => other.id === entry.id)) throw new Error(`duplicate id ${entry.id}`);
  cases.push(entry);
}
function fail(id: string, kind: Kind, spec: string[], lines: string[], expect: State = "error", file?: string): void {
  add({ id, group: "fail", expect, kind, spec, lines, ...(file ? { file } : {}) });
}
function drawn(id: string, spec: string[], lines: string[], expect: State = "rendered", writes = false): void {
  add({ id, group: "drawn", expect, spec, lines, writes });
}
const hex = (code: number): string => code.toString(16).padStart(4, "0").toUpperCase();

// ---- S8 rows, failing ------------------------------------------------------------------------

// S8-1 banner: a line that is not PlantUML, a broken class body, a diagram with nothing in it,
// banner drawn plain or by hand.
fail("base_banner", "banner", ["S8-1", "TWIN-BASE"], uml("Alice -> Bob: hello", "this is not plantuml ((( ###"));
fail("s1_class_body", "banner", ["S8-1"], uml("class A {", "  +x : int", "activate ??? !!"));
fail("s1_empty", "banner", ["S8-1"], uml());
fail("s1_sketchy_outline", "banner", ["S8-1"], uml("!theme sketchy-outline", BAD_UML));
fail("s1_option_handwritten", "banner", ["S8-1"], uml("!option handwritten true", BAD_UML));
fail("s1_skinparam_handwritten", "banner", ["S8-1"], uml("skinparam handwritten true", BAD_UML));

// S8-2 unsupported kinds the engine answers with the picture.
fail("base_unsupported", "unsupported", ["S8-2", "TWIN-BASE"], ["@startmath", "((((", "@endmath"]);
for (const word of ["board", "bpm", "chen", "chronology", "crash", "def", "dot", "files", "flow", "git", "gitgraph", "hcl", "latex", "sprites", "wire"]) {
  fail(`s2_${word}`, "unsupported", ["S8-2"], [`@start${word}`, "a", `@end${word}`]);
}

// S8-3 JSON and YAML start words.
fail("base_json", "json", ["S8-3", "TWIN-BASE"], json(BAD_JSON));
fail("base_yaml", "yaml", ["S8-3", "TWIN-BASE"], yaml(...BAD_YAML));
for (const word of ["json5", "jsonc"]) fail(`s3_${word}`, "json", ["S8-3"], [`@start${word}`, BAD_JSON, `@end${word}`]);
for (const word of ["yaml5", "yamlc"]) fail(`s3_${word}`, "yaml", ["S8-3"], [`@start${word}`, ...BAD_YAML, `@end${word}`]);

// S8-4 EBNF start words.
fail("base_ebnf", "ebnf", ["S8-4", "TWIN-BASE"], ebnf(BAD_EBNF));
for (const word of ["ebnf2", "ebnfx"]) fail(`s4_${word}`, "ebnf", ["S8-4"], [`@start${word}`, BAD_EBNF, `@end${word}`]);

// S8-5 the start line. Each character from U+0001 to U+0020 (U+000A and U+000D end a line, so they
// cannot stand before @start on it) and the no-break space, under a comment line so that the page
// does not trim it.
for (let code = 1; code <= 0x20; code += 1) {
  if (code === 0x0a || code === 0x0d) continue;
  fail(`s5_char_U${hex(code)}`, "json", ["S8-5", "S8-5-chars"], ["' c", `${String.fromCharCode(code)}@startjson`, BAD_JSON, "@endjson"]);
}
fail("s5_char_U00A0", "json", ["S8-5", "S8-5-chars"], ["' c", " @startjson", BAD_JSON, "@endjson"]);
fail("s5_chars_mixed", "json", ["S8-5", "S8-5-chars"], ["' c", "\u0001\u001f  \t@startjson", BAD_JSON, "@endjson"]);
for (const [word, kind] of [["JSON5", "json"], ["json_x", "json"], ["jsonyaml", "json"], ["EBNF123", "ebnf"]] as const) {
  const data = kind === "json" ? BAD_JSON : BAD_EBNF;
  fail(`s5_word_${word}_end`, kind, ["S8-5", "S8-5-suffix"], [`@start${word}`, data, `@end${word}`]);
  fail(`s5_word_${word}_noend`, kind, ["S8-5", "S8-5-suffix"], [`@start${word}`, data]);
}
fail("s5_comment_json", "json", ["S8-5", "S8-5-comment"], ["/'", "@startjson5", "'/", BAD_JSON]);
fail("s5_comment_yaml", "yaml", ["S8-5", "S8-5-comment"], ["/' note", "@startyamlx", "'/", ...BAD_YAML]);
fail("s5_comment_ebnf", "ebnf", ["S8-5", "S8-5-comment"], ["/'", "@startebnf", "'/", BAD_EBNF]);
// Not start lines: the engine draws the banner.
for (const [name, start] of [["backslash", "\\startjson"], ["upper", "@STARTjson"], ["space", "@ startjson"]] as const) {
  fail(`s5_neg_${name}`, "banner", ["S8-5", "S8-5-negative"], [start, BAD_JSON, "@endjson"]);
}
for (const [name, char] of [["U200B", "​"], ["U0085", "\u0085"], ["U0000", "\u0000"]] as const) {
  fail(`s5_neg_${name}_start`, "banner", ["S8-5", "S8-5-negative"], [`${char}@startjson`, BAD_JSON, "@endjson"]);
  fail(`s5_neg_${name}_comment`, "banner", ["S8-5", "S8-5-negative"], ["' c", `${char}@startjson`, BAD_JSON, "@endjson"]);
}
for (const [name, char] of [["U2003", " "], ["U3000", "　"], ["UFEFF", "﻿"], ["U202F", " "]] as const) {
  fail(`s5_neg_${name}_comment`, "banner", ["S8-5", "S8-5-negative"], ["' c", `${char}@startjson`, BAD_JSON, "@endjson"]);
  // S8-6 the same characters at the very start of the block are trimmed by the page.
  drawn(`s6_${name}_json_valid`, ["S8-6"], [`${char}@startjson`, '{"a": 1}', "@endjson"]);
  drawn(`s6_${name}_uml_valid`, ["S8-6"], [`${char}@startuml`, "Alice -> Bob", "@enduml"]);
  fail(`s6_${name}_json`, "json", ["S8-6"], [`${char}@startjson`, BAD_JSON, "@endjson"]);
  fail(`s6_${name}_yaml`, "yaml", ["S8-6"], [`${char}@startyaml`, ...BAD_YAML, "@endyaml"]);
  fail(`s6_${name}_ebnf`, "ebnf", ["S8-6"], [`${char}@startebnf`, BAD_EBNF, "@endebnf"]);
  fail(`s6_${name}_json_spaces`, "json", ["S8-6"], [`  \t${char} @startjson`, BAD_JSON, "@endjson"]);
}
// S8-7 U+0000 before @start in a .puml file.
fail("s7_puml_start", "json", ["S8-7"], ["\u0000@startjson", BAD_JSON, "@endjson"], "error", "u0_start.puml");
fail("s7_puml_comment", "json", ["S8-7"], ["' c", "\u0000@startjson", BAD_JSON, "@endjson"], "error", "u0_comment.puml");

// S8-8 the pictures with more than their message.
for (const kind of KINDS) {
  const tag = ["S8-8"];
  fail(`s8_${kind}_title`, kind, tag, failing(kind, ["title Data"]));
  fail(`s8_${kind}_blueprint`, kind, tag, failing(kind, ["!theme blueprint"]));
  fail(`s8_${kind}_style_background`, kind, tag, failing(kind, STYLE_BACKGROUND));
  fail(`s8_${kind}_skinparam_background`, kind, tag, failing(kind, ["skinparam backgroundColor #EEEEFF"]));
  fail(`s8_${kind}_sketchy_shapes`, kind, tag, failing(kind, ["!theme sketchy-outline"]));
  fail(`s8_${kind}_header`, kind, tag, failing(kind, ["header H"]));
  fail(`s8_${kind}_legend`, kind, tag, failing(kind, ["legend", "L", "endlegend"]));
  fail(`s8_${kind}_title_header_legend_blueprint`, kind, tag, failing(kind, ["title Data", "header H", "legend", "L", "endlegend"], ["!theme blueprint"]));
  const before: Array<[string, string[]]> = [
    ["comment", ["' a comment"]], ["block_comment", ["/' a comment", "on two lines '/"]], ["theme", ["!theme plain"]],
    ["option", ["!option handwritten true"]], ["variable", ["!$a = 1"]], ["skinparam", ["skinparam backgroundColor #EEEEEE"]],
    ["front_matter", ["---", "title: x", "---"]], ["blank", ["", "", ""]], ["comment_blank", ["' c", "", ""]],
  ];
  for (const [name, lines] of before) fail(`s8_${kind}_before_${name}`, kind, [...tag, "S8-8-before"], failing(kind, [], lines));
}

// S8-9 the source also writes its message in a title the error picture draws, or in a comment.
for (const kind of ["banner", "json", "yaml", "ebnf"] as const) {
  fail(`s9_${kind}_title`, kind, ["S8-9"], failing(kind, [`title ${MESSAGES[kind]}`]));
}
fail("s9_unsupported_title", "unsupported", ["S8-9", "KI148-b"], failing("unsupported", [`title ${UNSUP_MSG}`]), "rendered");
for (const kind of KINDS) {
  fail(`s9_${kind}_comment`, kind, ["S8-9"], failing(kind, [`' ${MESSAGES[kind]}`]));
  fail(`s9_${kind}_comment_before`, kind, ["S8-9"], failing(kind, [], [`' ${MESSAGES[kind]}`, `/' ${MESSAGES[kind]} '/`]));
}

// ---- S8 rows, drawn --------------------------------------------------------------------------

// S8-10: the messages in each place of a drawn diagram.
const places: Array<[string, (message: string) => string[]]> = [
  ["json_value", (m) => json(JSON.stringify({ a: m }))],
  ["yaml_value", (m) => yaml(`a: "${m}"`)],
  ["title", (m) => uml(`title ${m}`, "class A")],
  ["json_title", (m) => json(`title ${m}`, '{"a": 1}')],
  ["note", (m) => uml("Alice -> Bob", `note over Bob : ${m}`)],
  ["message", (m) => uml(`Alice -> Bob : ${m}`)],
  ["salt", (m) => ["@startsalt", "{", m, "}", "@endsalt"]],
  ["creole", (m) => ["@startcreole", m, "@endcreole"]],
  ["mindmap_root", (m) => ["@startmindmap", `*_ ${m}`, "@endmindmap"]],
  ["wbs_root", (m) => ["@startwbs", `*_ ${m}`, "@endwbs"]],
  ["mainframe", (m) => uml(`mainframe ${m}`, "Alice -> Bob")],
  ["header", (m) => uml(`header ${m}`, "Alice -> Bob")],
  ["footer", (m) => uml(`footer ${m}`, "Alice -> Bob")],
  ["legend", (m) => uml("legend", m, "endlegend", "Alice -> Bob")],
  ["caption", (m) => uml(`caption ${m}`, "Alice -> Bob")],
  ["comment", (m) => uml(`' ${m}`, `/' ${m} '/`, "Alice -> Bob")],
  ["terminal", (m) => ebnf(`a = "${m}" ;`)],
  ["special", (m) => ebnf(`a = ? ${m} ? ;`)],
  ["ebnf_comment", (m) => ebnf(`(* ${m} *)`, 'a = "x" ;')],
];
for (const kind of KINDS) {
  for (const [place, build] of places) drawn(`r_${place}_${kind}`, ["S8-10", `S8-10-${place}`], build(MESSAGES[kind]), "rendered", true);
  for (const [name, line] of [["sketchy_outline", "!theme sketchy-outline"], ["option_handwritten", "!option handwritten true"], ["skinparam_handwritten", "skinparam handwritten true"]] as const) {
    drawn(`r_hand_${name}_${kind}`, ["S8-10", "S8-10-handwritten"], uml(line, `title ${MESSAGES[kind]}`, "class A"), "rendered", true);
    drawn(`r_hand_ebnf_${name}_${kind}`, ["S8-10", "S8-10-handwritten"], ebnf(line, `(* ${MESSAGES[kind]} *)`, 'a = "x" ;'), "rendered", true);
  }
  // "Under any style": the same two places under a <style> block.
  const style = ["<style>", "root {", " FontName monospaced", " FontColor #C00000", " BackGroundColor #FFFFEE", "}", "</style>"];
  drawn(`r_style_${kind}`, ["S8-10", "S8-10-style"], uml(...style, `title ${MESSAGES[kind]}`, "class A"), "rendered", true);
  drawn(`r_style_ebnf_${kind}`, ["S8-10", "S8-10-style"], ebnf(...style, `(* ${MESSAGES[kind]} *)`, 'a = "x" ;'), "rendered", true);
}
// S8-11: a message of another kind.
drawn("r_other_uml_json", ["S8-11"], uml(`title ${JSON_MSG}`, "class A"), "rendered", true);
drawn("r_other_yaml_json", ["S8-11"], yaml(`a: ${JSON_MSG}`), "rendered", true);
drawn("r_other_json_yaml", ["S8-11"], json(JSON.stringify({ a: YAML_MSG })), "rendered", true);
drawn("r_other_uml_ebnf", ["S8-11"], uml(`title ${EBNF_MSG}`, "class A"), "rendered", true);
drawn("r_other_json_ebnf", ["S8-11"], json(JSON.stringify({ a: EBNF_MSG })), "rendered", true);
// S8-12: suffixed start words that write their message once.
drawn("r_suffix_json5", ["S8-12"], ["@startjson5", JSON.stringify({ a: JSON_MSG }), "@endjson5"], "rendered", true);
drawn("r_suffix_yamlx", ["S8-12"], ["@startyamlx", `title ${YAML_MSG}`, "a: 1", "@endyaml"], "rendered", true);
drawn("r_suffix_ebnf2", ["S8-12"], ["@startebnf2", `a = "${EBNF_MSG}" ;`, "@endebnf"], "rendered", true);
drawn("r_suffix_uml5", ["S8-12"], ["@startuml5", `title ${BANNER_MSG}`, "Alice -> Bob", "@enduml"], "rendered", true);
drawn("r_suffix_salt5", ["S8-12"], ["@startsalt5", "{", JSON_MSG, "}", "@endsalt"], "rendered", true);

// ---- Known issues ----------------------------------------------------------------------------

// KI line 148: a failed diagram counts as drawn when its source also writes its message where the
// error picture does not draw it. Expected state "rendered" (the miss the Known issue describes).
const ki = (id: string, kind: Kind, tag: string, lines: string[]): void => fail(id, kind, ["KI148", tag], lines, "rendered");
for (const kind of ["json", "yaml"] as const) {
  ki(`k148a_${kind}_legend`, kind, "KI148-a", failing(kind, ["legend", MESSAGES[kind], "endlegend"]));
  ki(`k148a_${kind}_header`, kind, "KI148-a", failing(kind, [`header ${MESSAGES[kind]}`]));
  ki(`k148a_${kind}_footer`, kind, "KI148-a", failing(kind, [`footer ${MESSAGES[kind]}`]));
}
ki("k148b_unsupported_legend", "unsupported", "KI148-b", failing("unsupported", ["legend", UNSUP_MSG, "endlegend"]));
// KI148-c "a title, legend or other text of an empty @startuml diagram". Title and legend forms are
// expected to draw (KI line 145): they are listed with the drawn cases; the forms below are the
// texts of an empty diagram tried to obtain an error picture.
ki("k148c_empty_variable", "banner", "KI148-c", uml(`!$a = "${BANNER_MSG}"`));
ki("k148c_empty_log", "banner", "KI148-c", uml(`!log ${BANNER_MSG}`));
ki("k148c_empty_if", "banner", "KI148-c", uml("!if 0", `title ${BANNER_MSG}`, "!endif"));
ki("k148c_empty_procedure", "banner", "KI148-c", uml("!procedure $p()", BANNER_MSG, "!endprocedure"));
fail("k148c_empty_none_theme_comment", "banner", ["KI145", "S8-9"], uml("!theme _none_", `' ${BANNER_MSG}`));
// KI148-d in the data or rule that fails.
ki("k148d_json", "json", "KI148-d", json(`{"a": "${JSON_MSG}",, }`));
ki("k148d_yaml", "yaml", "KI148-d", yaml(`a: "${YAML_MSG}"`, ...BAD_YAML));
ki("k148d_ebnf", "ebnf", "KI148-d", ebnf(`a = [ "${EBNF_MSG}" ;`));
ki("k148d_banner", "banner", "KI148-d", uml(`this is not plantuml ${BANNER_MSG} (((`));
ki("k148d_unsupported", "unsupported", "KI148-d", ["@startmath", UNSUP_MSG, "@endmath"]);
// KI148-e after the line where the engine stopped reading.
ki("k148e_banner", "banner", "KI148-e", uml(BAD_UML, `note over Bob : ${BANNER_MSG}`));
ki("k148e_banner_title", "banner", "KI148-e", uml(BAD_UML, `title ${BANNER_MSG}`));
ki("k148e_json", "json", "KI148-e", json(BAD_JSON, `title ${JSON_MSG}`));
ki("k148e_yaml", "yaml", "KI148-e", yaml(...BAD_YAML, `x: ${YAML_MSG}`));
// EBNF: a terminal, a title and a comment after the rule that fails.
ki("k148e_ebnf_terminal", "ebnf", "KI148-e", ebnf(BAD_EBNF, `b = "${EBNF_MSG}" ;`));
ki("k148e_ebnf_title", "ebnf", "KI148-e", ebnf(BAD_EBNF, `title ${EBNF_MSG}`));
ki("k148e_ebnf_comment", "ebnf", "KI148-e", ebnf(BAD_EBNF, `(* ${EBNF_MSG} *)`));
for (const kind of KINDS) {
  // KI148-f on the @start line.
  ki(`k148f_${kind}`, kind, "KI148-f", failing(kind, [], [], ` ${MESSAGES[kind]}`));
  // KI148-g on a line before it outside a comment.
  ki(`k148g_${kind}_plain`, kind, "KI148-g", failing(kind, [], [MESSAGES[kind]]));
  ki(`k148g_${kind}_variable`, kind, "KI148-g", failing(kind, [], [`!$x = "${MESSAGES[kind]}"`]));
  // KI148-h after the @end line.
  ki(`k148h_${kind}`, kind, "KI148-h", failing(kind, [], [], "", [MESSAGES[kind]]));
  // KI148-i in a variable or function never used.
  ki(`k148i_${kind}_variable`, kind, "KI148-i", failing(kind, [`!$a = "${MESSAGES[kind]}"`]));
  ki(`k148i_${kind}_function`, kind, "KI148-i", failing(kind, ["!function $f()", `!return "${MESSAGES[kind]}"`, "!endfunction"]));
  // KI148-j in an !if branch not taken.
  ki(`k148j_${kind}`, kind, "KI148-j", failing(kind, ["!if (1 == 0)", `title ${MESSAGES[kind]}`, "!endif"]));
  // KI148-k in a link tooltip.
  ki(`k148k_${kind}`, kind, "KI148-k", failing(kind, [`title [[http://example.com{${MESSAGES[kind]}} t]]`]));
}

// KI line 149: a drawn diagram counts as failed. Expected state "error" (the false alarm).
const alarm = (id: string, tag: string, lines: string[]): void => drawn(id, ["KI149", tag], lines, "error", true);
alarm("k149_participant_banner", "KI149-participant", uml(`participant "${BANNER_MSG}" as A`, "A -> A"));
alarm("k149_participant_unsupported", "KI149-participant", uml(`participant "${UNSUP_MSG}" as A`, "A -> A"));
for (const kind of KINDS) {
  const m = MESSAGES[kind];
  const frame = (...lines: string[]): string[] => kind === "json" ? json(...lines, '{"a": 1}')
    : kind === "yaml" ? yaml(...lines, "a: 1") : kind === "ebnf" ? ebnf(...lines, 'a = "x" ;') : uml(...lines, "Alice -> Bob");
  alarm(`k149_variable_twice_${kind}`, "KI149-variable", frame(`!$a = "${m}"`, "title $a", "caption $a"));
  alarm(`k149_function_twice_${kind}`, "KI149-function", frame("!function $f()", `!return "${m}"`, "!endfunction", "title $f()", "caption $f()"));
  // The cut keeps the message out of the source: the banner is a pattern, so it is cut inside "From".
  const cut = kind === "banner" ? 3 : Math.floor(m.length / 2);
  alarm(`k149_joined_${kind}`, "KI149-joined", frame(`!$a = "${m.slice(0, cut)}" + "${m.slice(cut)}"`, "title $a"));
}
const escaped: Record<Kind, [string, string]> = {
  banner: ["[From textarea <U+0028>line 3) ]", "[From textarea &#40;line 3) ]"],
  unsupported: [`<U+0044>${UNSUP_MSG.slice(1)}`, `&#68;${UNSUP_MSG.slice(1)}`],
  json: ["Your data does not sound like JSON dat<U+0061>", "Your data does not sound like JSON dat&#97;"],
  yaml: ["Your data does not sound like YAML dat<U+0061>", "Your data does not sound like YAML dat&#97;"],
  ebnf: ["Syntax error<U+0021>", "Syntax error&#33;"],
};
for (const kind of KINDS) {
  const frame = (text: string): string[] => kind === "json" ? json(`title ${text}`, '{"a": 1}')
    : kind === "yaml" ? yaml(`title ${text}`, "a: 1") : kind === "ebnf" ? ebnf(`title ${text}`, 'a = "x" ;') : uml(`title ${text}`, "class A");
  alarm(`k149_escape_u_${kind}`, "KI149-escape", frame(escaped[kind][0]));
  alarm(`k149_escape_entity_${kind}`, "KI149-escape", frame(escaped[kind][1]));
}
alarm("k149_terminals_ebnf", "KI149-terminals", ebnf('a = "Syntax", "error!" ;'));
alarm("k149_split_json", "KI149-split", json("title Your data does not sound like <b>JSON</b> data", '{"a": 1}'));
alarm("k149_split_yaml", "KI149-split", yaml("title Your data does not sound like <b>YAML</b> data", "a: 1"));
alarm("k149_strings_ebnf", "KI149-comment-marks", ebnf('a = "/\'", "Syntax error!", "\'/" ;'));
alarm("k149_strings_json", "KI149-comment-marks", json(`{"a": "/'", "b": "${JSON_MSG}", "c": "'/"}`));
alarm("k149_strings_uml", "KI149-comment-marks", uml('Alice -> Bob : "/\'"', `Alice -> Bob : ${BANNER_MSG}`, 'Alice -> Bob : "\'/"'));

// KI line 145: empty @startuml diagrams drawn without a banner (C-drawn).
const empties: Array<[string, string[]]> = [
  ["skinparam", ["skinparam backgroundColor #EEEEEE"]], ["style", STYLE_BACKGROUND], ["scale", ["scale 2"]], ["theme_plain", ["!theme plain"]],
  ["title", ["title T"]], ["header", ["header H"]], ["footer", ["footer F"]], ["caption", ["caption C"]], ["legend", ["legend", "L", "endlegend"]],
  ["mainframe", ["mainframe M"]], ["pragma", ["!pragma layout smetana"]],
];
for (const [name, lines] of empties) drawn(`k145_empty_${name}`, ["KI145"], uml(...lines));
for (const [name, lines] of [["title", [`title ${BANNER_MSG}`]], ["legend", ["legend", BANNER_MSG, "endlegend"]],
  ["header", [`header ${BANNER_MSG}`]], ["footer", [`footer ${BANNER_MSG}`]], ["caption", [`caption ${BANNER_MSG}`]], ["mainframe", [`mainframe ${BANNER_MSG}`]]] as const) {
  drawn(`k148c_empty_${name}_drawn`, ["KI145", "KI148-c"], uml(...lines), "rendered", true);
  drawn(`k148c_empty_none_theme_${name}`, ["KI145", "KI148-c"], uml("!theme _none_", ...lines), "rendered", true);
}
// KI line 150 and line 144: looks wrong, drawn without an error (C-drawn).
drawn("k150_double_semicolon", ["KI150"], ebnf('a = "x" ;;'));
drawn("k144_yaml_flow_open", ["KI144-yaml-open"], yaml("a: [1, 2"));
drawn("k144_yaml_flow_map_open", ["KI144-yaml-open"], yaml("a: {b: 1"));

// ---- One valid diagram of each @start kind the engine draws, and more uml diagram types --------

const start = (word: string, ...lines: string[]): string[] => [`@start${word}`, ...lines, `@end${word}`];
const valid: Array<[string, string[]]> = [
  ["chart", start("chart", "h-axis [Jan, Feb]", 'bar "s" [1, 2]')], ["creole", start("creole", "**bold** text")],
  ["ebnf", ebnf('a = "x" ;')], ["gantt", start("gantt", "[A] lasts 2 days")], ["json", json('{"a": 1}')],
  ["mindmap", start("mindmap", "* root", "** child")], ["nwdiag", start("nwdiag", "network n {", " a;", "}")],
  ["packetdiag", start("packetdiag", "0-7: a", "8-15: b")], ["project", start("project", "[A] lasts 2 days")],
  ["regex", start("regex", "a(b|c)*")], ["salt", start("salt", "{", " [OK]", "}")], ["uml", uml("Alice -> Bob")],
  ["wbs", start("wbs", "* root", "** child")], ["yaml", yaml("a: 1")],
  ["uml_class", uml("class A {", "  +x : int", "}", "A <|-- B", "note right of A : n")],
  ["uml_usecase", uml("actor U", "U --> (Login)")], ["uml_component", uml("[Web] --> [API]", "database D")],
  ["uml_state", uml("[*] --> S1", "S1 --> [*]")], ["uml_activity", uml("start", ":Do;", "if (ok?) then (yes)", ":A;", "endif", "stop")],
  ["uml_object", uml("object o1", "o1 : a = 1")], ["uml_deployment", uml("node N {", "  artifact a", "}")],
  ["uml_sequence_rich", uml("title T", "header H", "footer F", "legend", "L", "endlegend", "autonumber", "Alice -> Bob : x", "activate Bob", "Bob --> Alice : y", "note over Alice, Bob : n", "group g", "Alice -> Alice", "end")],
  ["uml_link", uml("class A [[http://example.com{tip} label]]")],
  ["uml_handwritten", uml("skinparam handwritten true", "class A")], ["uml_creole_marks", uml("title <w>wavy</w> <u>under</u> <s>strike</s> <b>bold</b> <i>it</i>", "class A")],
  ["uml_colored", uml("title <color:#33FF02>green</color> <color:#FF0000>red</color>", "rectangle R #33FF02")],
];
for (const [name, lines] of valid) drawn(`valid_${name}`, [name.startsWith("uml_") ? "VALID-uml-types" : "VALID-kinds"], lines);
// The engine also reads `@startexplain<kind>`: these eleven words draw (seven of them an empty
// picture). `explaincreole`, `explainjson` and `explainyaml` answer onError and the other words the
// unsupported picture (analysis/start-kinds.py). One failure of each of those two pictures follows.
for (const name of ["chart", "ebnf", "gantt", "mindmap", "nwdiag", "packetdiag", "project", "regex", "salt", "uml", "wbs"]) {
  const body = valid.find(([kind]) => kind === name)![1].slice(1, -1);
  drawn(`valid_explain_${name}`, ["VALID-explain"], start(`explain${name}`, ...body));
}
fail("s1_explain_regex", "banner", ["S8-1"], start("explainregex", "((("));
fail("s2_explain_math", "unsupported", ["S8-2"], start("explainmath", "a"));

// ---- Every bundled theme ---------------------------------------------------------------------

export function themeCases(themes: readonly string[]): Case[] {
  const list: Case[] = [];
  for (const theme of themes) {
    const line = `!theme ${theme}`;
    for (const kind of KINDS) {
      const lines = kind === "banner" ? uml(line, "Alice -> Bob: hello", "this is not plantuml ((( ###")
        : kind === "unsupported" ? failing(kind, [], [line]) : failing(kind, [line]);
      list.push({ id: `theme_${theme}_fail_${kind}`, group: "fail", expect: "error", kind, spec: ["THEME", `THEME-${theme}`], lines });
    }
    // The unsupported source above has its theme line before the start line; this one has it after.
    list.push({ id: `theme_${theme}_inside_unsupported`, group: "fail", expect: "error", kind: "unsupported", spec: ["THEME", `THEME-${theme}`], lines: failing("unsupported", [line]) });
    const good: Array<[string, string[]]> = [["uml", uml(line, "Alice -> Bob: hello")], ["json", json(line, '{"a": 1}')], ["yaml", yaml(line, "a: 1")], ["ebnf", ebnf(line, 'a = "x" ;')]];
    for (const [name, lines] of good) list.push({ id: `theme_${theme}_drawn_${name}`, group: "drawn", expect: "rendered", spec: ["THEME", `THEME-${theme}`], lines });
    // S8-10 "under any style or bundled theme": a drawn diagram writes each message under the theme,
    // in one place per message (a title, a JSON value, a YAML value, an EBNF terminal).
    const writing: Array<[Kind, string[]]> = [
      ["banner", uml(line, `title ${BANNER_MSG}`, "class A")], ["unsupported", uml(line, `title ${UNSUP_MSG}`, "class A")],
      ["json", json(line, JSON.stringify({ a: JSON_MSG }))], ["yaml", yaml(line, `a: "${YAML_MSG}"`)],
      ["ebnf", ebnf(line, `a = "${EBNF_MSG}" ;`)],
    ];
    for (const [kind, lines] of writing) {
      list.push({ id: `theme_${theme}_writes_${kind}`, group: "drawn", expect: "rendered", writes: true, spec: ["S8-10", "S8-10-theme", "THEME", `THEME-${theme}`], lines });
    }
    // An empty diagram under the theme: only _none_ was seen to answer the banner (KI line 145, "most bundled themes").
    list.push(theme === "_none_"
      ? { id: `theme_${theme}_empty`, group: "fail", expect: "error", kind: "banner", spec: ["KI145", `THEME-${theme}`], lines: uml(line) }
      : { id: `theme_${theme}_empty`, group: "drawn", expect: "any", spec: ["KI145", `THEME-${theme}`], lines: uml(line) });
  }
  return list;
}

// ---- Fixture and Chromium test sources -------------------------------------------------------

export function fixtureCases(root: string): Case[] {
  const file = path.join(root, "test/page/modules/plantuml-fixtures/syntax-error-pictures.json");
  const entries = JSON.parse(fs.readFileSync(file, "utf8")) as Array<{ name: string; state: State; source: string }>;
  return entries.map((entry, index) => ({
    id: `fix_${String(index).padStart(2, "0")}`, group: entry.state === "error" ? "fail" as const : "drawn" as const,
    // Several drawn sources of the fixture write an engine message on purpose.
    writes: entry.state === "rendered",
    expect: entry.state, spec: ["FIX", `FIX: ${entry.name}`], lines: entry.source.split(/\r\n|\r|\n/u),
  }));
}

/** The FAILED and DRAWN arrays of the Chromium test, read from the test file itself. */
export function chromiumTestCases(root: string): Case[] {
  const text = fs.readFileSync(path.join(root, "test/page/plantumlErrorPicture.test.ts"), "utf8");
  const slice = text.slice(text.indexOf("const uml ="), text.indexOf("const DOCUMENT ="));
  const code = transformSync(`${slice}\nmodule.exports = { FAILED, DRAWN };`, { loader: "ts", format: "cjs" }).code;
  const holder: { exports: { FAILED: Array<[string, string[]]>; DRAWN: Array<[string, string[]]> } } = { exports: { FAILED: [], DRAWN: [] } };
  new Function("module", code)(holder);
  const list = (rows: Array<[string, string[]]>, group: "fail" | "drawn", prefix: string): Case[] => rows.map(([name, lines], index) => ({
    id: `${prefix}_${String(index).padStart(2, "0")}`, group, expect: group === "fail" ? "error" : "rendered",
    writes: group === "drawn", spec: ["CHT", `CHT: ${name}`], lines,
  }));
  return [...list(holder.exports.FAILED, "fail", "chtfail"), ...list(holder.exports.DRAWN, "drawn", "chtdrawn")];
}

// ---- Twins: drawn sources that imitate an error picture ---------------------------------------

/** Invisible text of the engine's creole: it takes room and is not written into the SVG. */
const hidden = (size: number, text: string): string => `<color:transparent><size:${size}><font:sans-serif>${text}</font></size></color>`;
const PAD = hidden(12, "<U+0020>") + hidden(6, "<U+0020>");

// One boxless mindmap node holding every line. The texts are shorter than the failure's (the text
// of <text> is never a candidate); hidden text sets every position and the picture's size.
function unsupportedTwin(): string[] {
  const text = [
    "<b>Diagram", "<U+0020>", 'Sorry, but the following directive ""@startmath"" no.', "<U+0020>",
    "Causes:", "- Typo.", "- Newer.", "<U+0020>", "Actions:", "- Check.", "- Upgrade.", "- Read.", "<U+0020>",
  ];
  const body = text.map((line) => hidden(3, "-") + line);
  body[0] = `<color:transparent><size:15><font:Courier><U+200B></font></size></color>${body[0]}`;
  body[2] += hidden(3, "r".repeat(21));
  body[body.length - 1] += "<color:transparent><size:8><sub><U+200B></sub></size></color>";
  const style = ["<style>", "mindmapDiagram {", " node {", " FontName sans-serif", " FontSize 12", " }", "}", "</style>"];
  return ["@startmindmap", "skinparam padding 1", ...style, `*_:${body[0]}`, ...body.slice(1, -1), `${body[body.length - 1]};`, "@endmindmap"];
}

const dataTwin = (word: string): string[] => ["@startcreole",
  `${hidden(17, "<U+200B>")}${PAD}<font:monospace>Your data does not sound like ${word} data</font>${PAD}<color:transparent><size:8><sub><U+200B></sub></size></color>`,
  "@endcreole"];

// The banner imitation: mindmap nodes on the left side, which the engine aligns on their right edge.
// The widest line of every node without a box is as wide as the box and its 5 pixel offset, so the
// box starts where the banner's rectangle does. Hidden bold glyphs make up each width to a fraction
// of a pixel, the root's hidden glyphs set the width of the picture, and subscripts add height.
const bold = (size: number, run: string): string => `<color:transparent><size:${size}><font:sans-serif><b>${run}</b></font></size></color>`;
const glyphs = (...runs: Array<[number, string]>): string => runs.map(([size, run]) => bold(size, run)).join("");
const lower = (size: number): string => `<color:transparent><size:${size}><sub><U+200B></sub></size></color>`;
const ink = (color: string, text: string, marks = "<b>", size = 14): string => `<color:${color}><size:${size}><font:sans-serif>${marks}${text}</font></size></color>`;
const LEAD = glyphs([5, "i"], [7, "'"], [5, "r"]); // 5 pixels
const green = (text: string, marks?: string): string => LEAD + ink("#33FF02", text, marks);
const bannerStyle = ["<style>", "mindmapDiagram {", " arrow {", "  LineColor transparent", " }", " .a {", " Padding 0 0 0 0", " Margin 0", " }",
  " .b {", " BackGroundColor #33FF02", " LineColor #33FF02", " LineThickness 1", " RoundCorner 0", " Shadowing 0", " Padding 2 0 3 1",
  " Margin 3 0 0 0", " }", "}", "</style>"];
const bannerTwin = ["@startmindmap", ...bannerStyle,
  `*_ ${glyphs([9, "e".repeat(37)], [8, "i"])}`,
  "left side",
  `**_ ${bold(17, "<U+200B>")}${LEAD}${ink("#33FF02", "PlantUML version", "<b><i>", 12)}${glyphs([10, "mmmm"], [4, "'"], [10, "r"], [7, "M"], [7, "m"])}${lower(16)}<<a>>`,
  `** ${ink("#000000", "[From textarea (line 3)")}${glyphs([4, "'"], [8, "i"], [10, "'"])}<<b>>`,
  `**_:${green("<U+0020>")}`,
  green("@startuml"),
  green("Alice -> Bob: hello"),
  green("this is not plantuml", "<b><w>"),
  `${LEAD}${ink("#FF0000", " Syntax Error?")}${glyphs([10, "mmmm"], [9, "i"], [11, "+"], [11, "+"], [11, "+"])}${lower(8)};<<a>>`,
  "@endmindmap"];

function twin(id: string, twinOf: string, lines: string[]): void {
  add({ id, group: "twin", expect: "any", writes: true, spec: ["TWIN"], lines, twinOf });
}
twin("twin_ebnf", "base_ebnf", ["@startcreole", "<font:sans-serif>Syntax error!</font>", "@endcreole"]);
twin("twin_json", "base_json", dataTwin("JSON"));
twin("twin_yaml", "base_yaml", dataTwin("YAML"));
twin("twin_unsupported", "base_unsupported", unsupportedTwin());
twin("twin_banner", "base_banner", bannerTwin);

// ---- R3: drawn sources that try to put a mark into the SVG ------------------------------------

const r3 = (id: string, lines: string[]): void => add({ id, group: "r3", expect: "any", spec: ["R3"], lines });
r3("r3_font_attribute", uml('title <font:a" data-cr525="1>text</font>', "class A"));
r3("r3_font_element", uml('title <font:a"/><cr525 data-cr525="1>text</font>', "class A"));
r3("r3_color_attribute", uml('title <color:#123456" data-cr525="1>text</color>', "class A"));
r3("r3_back_attribute", uml('title <back:red" data-cr525="1>text</back>', "class A"));
r3("r3_text_markup", uml('title <!-- cr525 --> <?cr525 x?> <defs><cr525/></defs> data-cr525="1"', "class A"));
r3("r3_text_markup_json", json(JSON.stringify({ a: '<!-- cr525 --><defs><g data-cr525="1"/></defs>' })));
r3("r3_link_tooltip", uml('title [[http://example.com/a"data-cr525="1{tip" data-cr525="2} label"x]]', "class A"));
r3("r3_link_target", uml("skinparam svgLinkTarget _cr525", "title [[http://example.com label]]", "class A"));
r3("r3_link_target_inject", uml('skinparam svgLinkTarget a" data-cr525="1', "title [[http://example.com label]]", "class A"));
r3("r3_pragma_interactive", uml("!pragma svginteractive true", "class A", "class B", "A -> B"));
// The control of the case above: the same diagram without the pragma line.
r3("r3_pragma_interactive_control", uml("class A", "class B", "A -> B"));
r3("r3_sprite_svg", uml('sprite $s <svg viewBox="0 0 10 10"><!--cr525--><rect data-cr525="1" width="10" height="10"/></svg>', "title <$s> t", "class A"));
// The sprite above draws none of its content. This one, in one line, draws elements: its path,
// circle and ellipse become elements of the picture, so everything around and on them is what the
// source could try to carry into the SVG.
const MARKS = 'data-cr525="1" class="cr525" id="cr525"';
const SPRITE = [
  `<svg ${MARKS} width="100" height="100" viewBox="0 0 100 100">`,
  "<!--cr525--><?cr525 x?><title>cr525title</title><desc>cr525desc</desc><style>cr525style{}</style><script>cr525script</script>",
  '<defs><path d="M2 2 L3 3"/></defs>',
  `<path ${MARKS} d="M10 10 L90 10 L90 90 Z" fill="#33FF02"/><circle ${MARKS} cx="30" cy="70" r="10" fill="#FF0000"/><ellipse ${MARKS} cx="70" cy="30" rx="10" ry="5"/>`,
  `<g ${MARKS}><path ${MARKS} d="M1 1 L9 9" stroke="#0000FF"/></g><a href="http://cr525.example" ${MARKS}><path d="M3 3 L4 4"/></a>`,
  '<image href="cr525.png" width="5" height="5"/></svg>',
].join("");
r3("r3_sprite_drawn", uml(`sprite $s ${SPRITE}`, "title <$s> t", "class A"));
r3("r3_img_data",uml("title <img data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciLz4=>", "class A"));
r3("r3_preserve_aspect_ratio", uml('skinparam preserveAspectRatio cr525" data-cr525="1', "class A"));
r3("r3_dimension_style", uml("skinparam svgDimensionStyle false", "class A"));
r3("r3_qualified_name", uml('class "a\\" data-cr525=\\"1" as X', 'class "<!--cr525-->" as Y'));
r3("r3_stereotype", uml("class A <<a' data-cr525='1>>"));
r3("r3_stereotype_comment", uml("class A <<x<!--cr525-->y>>"));
r3("r3_group_name", uml("package \"p' data-cr525='1\" {", "class A", "}"));
r3("r3_group_name_comment", uml('package "<!--cr525-->" as P {', "class A", "}"));
r3("r3_link_valid", uml("class A [[http://example.com/cr525{cr525 tip} cr525]]", "title [[http://example.com/t{cr525} label]]"));
// Colours the author chooses: the SVG carries them as attribute values.
r3("r3_author_colors", uml("skinparam backgroundColor #000000", "title <color:#33FF02>T</color>", "class R #33FF02", "class A #FF0000"));

export const staticCases: readonly Case[] = cases;
