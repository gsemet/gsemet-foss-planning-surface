// Coder probe, round 7: a CommonJS copy of isEngineErrorPicture of src/page/modules/plantumlDiagram.ts.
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
const SVG_TEXT = /<text\b[^>]*>([^<]*)<\/text>/gu;
const START = "@start";
const startWord = (written) => {
  for (const line of written.split(/\r\n|\r|\n/u)) {
    let at = 0;
    while (at < line.length && (line.charCodeAt(at) <= 0x20 || line.charCodeAt(at) === 0xa0)) at += 1;
    if (line.startsWith(START, at)) return line.slice(at + START.length).toLowerCase();
  }
  return undefined;
};
const countMessage = (text, message) => text.match(message)?.length ?? 0;
module.exports = (svg, source) => {
  const written = source.replace(PLANTUML_COMMENT, "");
  const word = startWord(written);
  const compactWritten = written.replace(/\s+/gu, "");
  const compactDrawn = Array.from(svg.matchAll(SVG_TEXT), (match) => match[1]).join("").replace(/\s+/gu, "");
  return ENGINE_MESSAGES.some((entry) => (entry.kind === undefined || word?.startsWith(entry.kind) === true)
    && countMessage(compactDrawn, entry.message) > countMessage(compactWritten, entry.message));
};
