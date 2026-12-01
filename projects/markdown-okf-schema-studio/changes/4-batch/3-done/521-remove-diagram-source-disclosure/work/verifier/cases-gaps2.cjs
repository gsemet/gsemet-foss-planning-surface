// Second round of matrix.cjs cases: the Known gaps whose first case did not reach the stated behaviour.
"use strict";
const NL = String.fromCharCode(10);
const U = "Diagram not supported by this release of PlantUML Sorry, but the following directive";
const J = "Your data does not sound like JSON data";
const B = "[From textarea (line 3) ]";
const BADJ = "{ \"a\": ";
const BADY = ["\t- : : :", "  x"];
const BADE = "a = [ \"x\" ;";
const uml = (...l) => ["@startuml", ...l, "@enduml"];
const kind = (k, ...l) => ["@start" + k, ...l, "@end" + k];
const A_ = (name, lines, extra = {}) => ({ name, want: "any", lines, ...extra });
const R_ = (name, lines, extra = {}) => ({ name, want: "rendered", lines, ...extra });
const E_ = (name, lines, extra = {}) => ({ name, want: "error", lines, ...extra });
const file = (name, ...l) => ({ files: { [name]: [...l, ""].join(NL) } });
const wholeJ = ["@startjson", BADJ, "@endjson"];
module.exports = {
  include: [
    A_("i1 start line from an include json", ["!include headj.puml", BADJ, "@endjson"], file("headj.puml", "@startjson")),
    A_("i2 uml block then include whole json", ["@startuml", "@enduml", "!include wj.puml"], file("wj.puml", ...wholeJ)),
    A_("i3 include whole json then uml block", ["!include wj.puml", "@startuml", "@enduml"], file("wj.puml", ...wholeJ)),
    A_("i4 comment block start then include", ["/'", "@startuml", "'/", "!include wj.puml"], file("wj.puml", ...wholeJ)),
    A_("i5 startuml include data only", uml("!include dataj.puml"), file("dataj.puml", BADJ)),
    A_("i6 startyaml head from include", ["!include heady.puml", ...BADY, "@endyaml"], file("heady.puml", "@startyaml")),
    A_("i7 startebnf head from include", ["!include heade.puml", BADE, "@endebnf"], file("heade.puml", "@startebnf")),
    A_("i8 startuml head then json include inside", ["@startuml", "!include headj.puml", BADJ, "@endjson", "@enduml"], file("headj.puml", "@startjson")),
    A_("i9 commented start then include whole ebnf", ["/'", "@startuml", "'/", "!include we.puml"], file("we.puml", "@startebnf", BADE, "@endebnf")),
    A_("i10 include sub of json", uml("!includesub subj.puml!P"), file("subj.puml", "!startsub P", ...wholeJ, "!endsub")),
    A_("i11 startjson body from include", ["@startjson", "!include dataj.puml", "@endjson"], file("dataj.puml", BADJ)),
    A_("i12 startjson5 comment block then startuml include", ["/'", "@startjson", "'/", "@startuml", "!include dataj.puml", "@enduml"], file("dataj.puml", BADJ)),
  ],
  unsupported: [
    R_("u1 math title writes unsupported sentence", kind("math", "title " + U, "x")),
    R_("u2 math legend writes unsupported sentence", kind("math", "legend", U, "end legend", "x")),
    E_("u3 math plain", kind("math", "x")),
    E_("u4 math titled", kind("math", "title A title", "x")),
    E_("u5 math cyborg background", kind("math", "!theme cyborg", "skinparam backgroundColor #33FF02", "x")),
    E_("u6 latex", kind("latex", "x")),
    E_("u7 ditaa", kind("ditaa", "+---+", "| A |", "+---+")),
    E_("u8 dot", kind("dot", "digraph G { a -> b }")),
    A_("u9 math title banner", kind("math", "title " + B, "x")),
  ],
  peek: [
    A_("note with embedded bad json", uml("note as N", "{{json", BADJ, "}}", "end note")),
    A_("note with embedded bad ebnf", uml("note as N", "{{ebnf", BADE, "}}", "end note")),
    A_("note with embedded bad sequence", uml("note as N", "{{", "this is not plantuml (((", "}}", "end note")),
  ],
  drawninc: [
    R_("d1 nested local include draws", uml("!include common.puml", "Alice -> Carol: participants from an included file"), { files: { "common.puml": "!include participants.puml" + NL, "participants.puml": 'participant "Included Carol" as Carol' + NL } }),
    R_("d2 include of a whole uml block draws", ["!include seq.puml"], file("seq.puml", "@startuml", "Alice -> Bob: from file", "@enduml")),
    R_("d3 json data from an include draws", ["@startjson", "!include good.puml", "@endjson"], file("good.puml", "[1, 2]")),
  ],
  blankstart: [
    ...[0x2003, 0x3000, 0xfeff, 0x202f].flatMap((cp) => { const c = String.fromCharCode(cp); const n = "U+" + cp.toString(16).toUpperCase(); return [
      A_(n + " valid sequence", [c + "@startuml", "Alice -> Bob: hi", "@enduml"]),
      A_(n + " valid json", [c + "@startjson", "[1, 2]", "@endjson"]),
      A_(n + " bad json", [c + "@startjson", BADJ, "@endjson"]),
    ]; }),
  ],
  include2: [
    A_("j1 ebnf wrapper include whole json", ["@startebnf", "!include wj.puml", "@endebnf"], file("wj.puml", ...wholeJ)),
    A_("j2 yaml wrapper include whole json", ["@startyaml", "!include wj.puml", "@endyaml"], file("wj.puml", ...wholeJ)),
    A_("j3 mindmap wrapper include whole json", ["@startmindmap", "!include wj.puml", "@endmindmap"], file("wj.puml", ...wholeJ)),
    A_("j4 json wrapper include whole yaml", ["@startjson", "!include wy.puml", "@endjson"], file("wy.puml", "@startyaml", ...BADY, "@endyaml")),
    A_("j5 yaml wrapper include whole ebnf", ["@startyaml", "!include we.puml", "@endyaml"], file("we.puml", "@startebnf", BADE, "@endebnf")),
    A_("j6 json wrapper include whole ebnf", ["@startjson", "!include we.puml", "@endjson"], file("we.puml", "@startebnf", BADE, "@endebnf")),
    A_("j7 mindmap wrapper include whole ebnf", ["@startmindmap", "!include we.puml", "@endmindmap"], file("we.puml", "@startebnf", BADE, "@endebnf")),
    A_("j8 salt wrapper include whole json", ["@startsalt", "!include wj.puml", "@endsalt"], file("wj.puml", ...wholeJ)),
    A_("j9 mindmap wrapper includesub json", ["@startmindmap", "!includesub subj.puml!P", "@endmindmap"], file("subj.puml", "!startsub P", ...wholeJ, "!endsub")),
    A_("j10 math wrapper include whole json", ["@startmath", "!include wj.puml", "@endmath"], file("wj.puml", ...wholeJ)),
  ],
  falsealarm: [
    E_("f1 joined parts banner", uml("!$a = \"[Fr\"", "!$b = \"om textarea (line 3) ]\"", "Alice -> Bob : $a$b")),
    E_("f2 joined parts json message", kind("json", "!$a = \"Your data does not\"", "!$b = \" sound like JSON data\"", "[ \"$a$b\" ]")),
    E_("f3 ebnf title escape U", kind("ebnf", "title Syntax error<U+0021>", "a = \"x\" ;")),
    E_("f4 ebnf title entity", kind("ebnf", "title Syntax error&#33;", "a = \"x\" ;")),
    E_("f5 note escape U banner", uml("note as N", "[From textarea (line 3) <U+005D>", "end note")),
    E_("f6 note entity banner", uml("note as N", "[From textarea (line 3) &#93;", "end note")),
    E_("f7 variable json twice", kind("json", "!$m = \"" + J + "\"", "[ \"$m\", \"$m\" ]")),
    E_("f8 yaml quoted key line", kind("yaml", "'Your data does not sound like YAML data': 1")),
    E_("f9 included json value", ["@startjson", "!include val.puml", "@endjson"], file("val.puml", "[ \"" + J + "\" ]")),
  ],
};
