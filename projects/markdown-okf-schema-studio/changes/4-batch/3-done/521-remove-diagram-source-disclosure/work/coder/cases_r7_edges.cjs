// Coder probe, round 7: start lines the comment and preprocessor handling may hide or show.
"use strict";
const BAD = "[1, 2,, ]";
module.exports = [
  { name: "multiline block comment holding @startuml, then @startjson5", expect: "error", lines: ["/'", "@startuml", "'/", "@startjson5", BAD, "@endjson"] },
  { name: "!if false holding @startuml, then @startjson5", expect: "error", lines: ["!if %false()", "@startuml", "!endif", "@startjson5", BAD, "@endjson"] },
  { name: "@startuml in a !if false after @startjsonc", expect: "error", lines: ["@startjsonc", "!if %false()", "@startuml", "!endif", BAD, "@endjson"] },
  { name: "quote comment with leading tab holding @startuml, then @startjson5", expect: "error", lines: ["\t' @startuml", "@startjson5", BAD, "@endjson"] },
  { name: "quote comment with leading nbsp holding @startuml, then @startjson5", expect: "error", lines: ["\u00a0' @startuml", "@startjson5", BAD, "@endjson"] },
  { name: "@startjson5 after a block comment on the same line", expect: "error", lines: ["/' x '/ @startjson5", BAD, "@endjson"] },
  { name: "@startjson5 with a trailing quote comment", expect: "error", lines: ["@startjson5 ' c", BAD, "@endjson"] },
];
