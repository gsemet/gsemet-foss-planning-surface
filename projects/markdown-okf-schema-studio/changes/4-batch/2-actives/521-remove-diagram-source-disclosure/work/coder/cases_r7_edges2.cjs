// Coder probe, round 7: a start line inside a multi-line /' '/ comment, which the engine reads as the start line.
"use strict";
module.exports = [
  { name: "multiline comment holding @startebnf2, then @startuml and a bad rule", expect: "error", lines: ["/'", "@startebnf2", "'/", "@startuml", 'a = [ "x" ;', "@enduml"] },
  { name: "multiline comment holding @startjson5, then @startuml and bad JSON", expect: "error", lines: ["/'", "@startjson5", "'/", "@startuml", "[1, 2,, ]", "@enduml"] },
  { name: "multiline comment holding @startjson5 only, bad JSON", expect: "error", lines: ["/'", "@startjson5", "'/", "[1, 2,, ]"] },
  { name: "multiline comment holding @startjson5, then a drawn @startuml", expect: "rendered", lines: ["/'", "@startjson5", "'/", "@startuml", "Alice -> Bob", "@enduml"] },
  { name: "multiline comment holding @startuml, then drawn @startjson5", expect: "error", lines: ["/'", "@startuml", "'/", "@startjson5", '{"a": 1}', "@endjson"] },
  { name: "multiline comment holding @startyamlx, then bad YAML", expect: "error", lines: ["/' note", "@startyamlx", "'/", "	- : : :", "  x"] },
];
