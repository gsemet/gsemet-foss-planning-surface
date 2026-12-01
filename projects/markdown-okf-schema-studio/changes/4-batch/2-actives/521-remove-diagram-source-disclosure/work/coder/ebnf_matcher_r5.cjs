// Coder probe, round 5: a CommonJS copy of the error-picture test of src/page/modules/plantumlDiagram.ts,
// for ebnf_probe_r5.cjs --match. Keep in step with the source.
"use strict";
const ENGINE_ERROR_PICTURE = new RegExp(
  "^<svg\\b[^>]*><defs/><g>(?:"
  + "(?:<text\\b[^>]*>[^<]*</text>)*<rect\\b[^>]*\\bfill=\"#33FF02\"[^>]*/>"
  + "<text\\b[^>]*>\\[From [^<]*\\(line \\d+\\)[^<]*\\]</text>"
  + "|<text\\b[^>]*>(?:Your data does not sound like (?:JSON|YAML) data"
  + "|Diagram not supported by this release of PlantUML)</text>"
  + ")",
  "u",
);
const SYNTAX_ERROR = "Syntax error!";
const PLANTUML_COMMENT = /\/'[\s\S]*?(?:'\/|(?![\s\S]))|^[ \t]*'.*$/gmu;
const FIRST_START = /^[ \t]*@start(\w*)/mu;
const SYNTAX_ERROR_TEXT = /<text\b[^>]*>Syntax error!<\/text>/gu;

module.exports = (svg, source) => {
  if (ENGINE_ERROR_PICTURE.test(svg)) return true;
  const written = source.replace(PLANTUML_COMMENT, "");
  if (FIRST_START.exec(written)?.[1].toLowerCase() !== "ebnf") return false;
  return (svg.match(SYNTAX_ERROR_TEXT) ?? []).length > written.split(SYNTAX_ERROR).length - 1;
};
