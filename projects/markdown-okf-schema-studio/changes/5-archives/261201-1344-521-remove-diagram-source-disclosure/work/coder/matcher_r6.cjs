// Coder probe, round 6: a CommonJS copy of isEngineErrorPicture of src/page/modules/plantumlDiagram.ts.
// Keep in step with the source.
"use strict";
const ENGINE_MESSAGES = [
  { message: /\[From[^[\]]*\(line\d+\)\]/gu },
  { message: /DiagramnotsupportedbythisreleaseofPlantUMLSorry,butthefollowingdirective/gu },
  { kind: "json", message: /YourdatadoesnotsoundlikeJSONdata/gu },
  { kind: "yaml", message: /YourdatadoesnotsoundlikeYAMLdata/gu },
  { kind: "ebnf", message: /Syntaxerror!/gu },
];
const PLANTUML_COMMENT = /\/'[\s\S]*?'\/|^[ \t]*'.*$/gmu;
const FIRST_START = /^[ \t]*@start(\w*)/mu;
const SVG_TEXT = /<text\b[^>]*>([^<]*)<\/text>/gu;
const countMessage = (text, message) => text.match(message)?.length ?? 0;
module.exports = (svg, source) => {
  const written = source.replace(PLANTUML_COMMENT, "");
  const kind = FIRST_START.exec(written)?.[1]?.toLowerCase();
  const compactWritten = written.replace(/\s+/gu, "");
  const compactDrawn = Array.from(svg.matchAll(SVG_TEXT), (match) => match[1]).join("").replace(/\s+/gu, "");
  return ENGINE_MESSAGES.some((entry) => (entry.kind === undefined || entry.kind === kind)
    && countMessage(compactDrawn, entry.message) > countMessage(compactWritten, entry.message));
};
