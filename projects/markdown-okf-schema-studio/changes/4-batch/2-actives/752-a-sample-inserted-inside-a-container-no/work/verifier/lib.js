// Loads the real page sample actions of the base and of the head, each transpiled from its commit by build-at.js.
const path = require("path");
const W = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-752";
const K = path.resolve(__dirname, "..");
process.env.NODE_PATH = path.join(W, "node_modules");
require("module").Module._initPaths();

function load(root) {
  const m = (p) => require(path.join(root, "src", p));
  const tools = m("page/modules/markdownTable").createMarkdownTableTools();
  const registry = m("page/modules/editActions").createEditActions([], tools);
  const apply = (id, value, start, end, arg) => {
    const edit = registry.byId.get(id).apply({
      value, selectionStart: start, selectionEnd: end, scope: "block", ...(arg === undefined ? {} : { arg }),
    });
    if (!edit) return { edit, result: value, selected: "" };
    const result = value.slice(0, edit.start) + edit.text + value.slice(edit.end);
    return { edit, result, selected: result.slice(edit.selectionStart, edit.selectionEnd) };
  };
  return { m, tools, registry, apply };
}
const base = load(path.join(K, "scratch/verify-base/out"));
const head = load(path.join(K, "scratch/verify-head/out"));

/** `‸` is the caret, `«` `»` a selection. */
function parse(marked) {
  let value = "", start = -1, end = -1;
  for (const c of marked) {
    if (c === "‸") start = end = value.length;
    else if (c === "«") start = value.length;
    else if (c === "»") end = value.length;
    else value += c;
  }
  return { value, start, end };
}

/** Every action that inserts a sample block, with its argument. */
const ALL = [["details"], ["admonition", "note"], ["dropdown"], ["deflist"], ["math", "display"], ["math", "aligned"],
  ["figure", "pic.png"], ["card"], ["grid"], ["vegaLite"], ["vega"], ["tabs"], ["plantuml"], ["mermaid"],
  ["table", "2x2"], ["htmlTable"], ["tableCaption"]];
const TWO = [["mermaid"], ["math", "display"]];

/**
 * Where the sample went: `after-text` when the block given is whole and the sample follows it, else `other`.
 * `rest` is the text after the block.
 */
function judge(side, id, arg, block, rest, caret) {
  const alone = side.apply(id, "", 0, 0, arg);
  const inside = side.apply(id, block + rest, caret, caret, arg);
  const want = block + "\n\n" + alone.result + (rest ? "\n\n" + rest.replace(/^\n+/, "") : "");
  return { ok: inside.result === want && inside.selected === alone.selected, result: inside.result };
}

/** The text before the sample, as written: where the edit starts. */
function place(side, id, arg, marked) {
  const { value, start, end } = parse(marked);
  const r = side.apply(id, value, start, end, arg);
  if (!r.edit) return "no edit";
  if (r.edit.start !== r.edit.end) return "replace " + JSON.stringify(value.slice(r.edit.start, r.edit.end));
  return JSON.stringify(value.slice(0, r.edit.start) + "§" + value.slice(r.edit.start));
}

module.exports = { base, head, parse, judge, place, ALL, TWO, W, K };
