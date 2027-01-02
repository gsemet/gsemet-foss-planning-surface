// Verifier probe: rows of the caret table the CR's tests do not build, `node probe8.cjs <root>`.
// `|` is the caret. Prints the text each action gives.
const path = require("node:path");

const root = path.resolve(process.argv[2]);
const load = (file) => require(path.join(root, "out", file));
const { createEditActions } = load("src/page/modules/editActions.js");
const { createMarkdownTableTools } = load("src/page/modules/markdownTable.js");
const registry = createEditActions([], createMarkdownTableTools());

const run = (id, arg, marked) => {
  const at = marked.indexOf("|>");
  const value = marked.replace("|>", "");
  const edit = registry.byId.get(id).apply({ value, selectionStart: at, selectionEnd: at, scope: "block", ...(arg ? { arg } : {}) });
  if (!edit) return "no edit";
  return value.slice(0, edit.start) + "«S»" + value.slice(edit.end);
};

const rows = [
  ["table action inside a table", "table", "1x1", "| a |\n| - |\n| b|>b |\n\nNext."],
  ["tableCaption inside a table", "tableCaption", undefined, "| a |\n| - |\n| b|>b |\n\nNext."],
  ["paragraph then table, no blank line", "mermaid", undefined, "one t|>wo\n| a |\n| - |\n| b |"],
  ["paragraph then ordered list", "mermaid", undefined, "one t|>wo\n1. item"],
  ["paragraph then fenced directive", "mermaid", undefined, "one t|>wo\n```{note}\nin\n```"],
  ["paragraph then rule", "mermaid", undefined, "one t|>wo\n***\ntext"],
];
for (const [label, id, arg, marked] of rows) console.log(`${label}: ${JSON.stringify(run(id, arg, marked))}`);
