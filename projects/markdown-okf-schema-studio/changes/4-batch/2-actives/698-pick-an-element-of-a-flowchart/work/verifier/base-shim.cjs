// Proof probe for "the new tests fail on the previous code": the new tests call one helper that
// the base does not export (diagramTargetOf, a field-by-field copy of a parsed element). Adding it
// to the loaded base module, without editing the source, lets those tests reach the behaviour they
// judge instead of stopping at "is not a function". Usage: node --require <this> ... (cwd = base).
const path = require("node:path");
const target = require(path.resolve(process.cwd(), "out/src/core/comments/diagramTarget.js"));
target.diagramTargetOf = ({ element, id, from, to, start, end, text }, diagram) => ({
  kind: "diagram",
  diagram,
  element,
  ...(id === undefined ? {} : { id }),
  ...(from === undefined ? {} : { from }),
  ...(to === undefined ? {} : { to }),
  start,
  end,
  text,
});
