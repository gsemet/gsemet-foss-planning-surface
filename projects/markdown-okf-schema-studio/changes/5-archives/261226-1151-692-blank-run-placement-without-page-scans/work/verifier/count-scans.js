// CR-692 verifier count: page scans (every `document.querySelectorAll` of the mapped-block selector)
// of one placement and of a whole content render, for 5 and 50 runs. The page bundle of each side is
// built by that side's own compiled harness from its own sources; the harness that runs it is the head's.
// It also checks that every run shows a block, in the expected container.
//
// Usage: node count-scans.js <head root> <base root>
"use strict";
const path = require("node:path");

const [head, base] = process.argv.slice(2);
const load = (root, ...parts) => require(path.join(path.resolve(root), "out", "test", "page", ...parts));
const { createRuntimeHarness, RuntimeElement } = load(head, "runtimeHarness.js");
const { patchMessage } = load(head, "runtimeTestSupport.js");

const p = (line) => ({ tag: "p", line, end: line });
const list = (line, end, items) => ({ tag: "ul", line, end, children: items });
const item = (line, end, ...children) => ({ tag: "li", line, end, children });
const note = (line, end, ...children) => ({ tag: "aside", line, end, cls: "admonition note", children: [{ tag: "p", cls: "admonition-title" }, ...children] });

// Each row: the shapes at line `at`, the run line, and the tag the block's parent must have.
const ROWS = {
  "top level": (at) => ({ shapes: [p(at), p(at + 8)], run: at + 4, parent: "MAIN" }),
  "quote": (at) => ({ shapes: [{ tag: "blockquote", line: at, end: at + 8, children: [p(at), p(at + 8)] }], run: at + 4, parent: "BLOCKQUOTE" }),
  "admonition": (at) => ({ shapes: [note(at, at + 8, p(at + 1), p(at + 7))], run: at + 4, parent: "ASIDE" }),
  "list item": (at) => ({ shapes: [list(at, at + 8, [item(at, at + 8, p(at), p(at + 8))])], run: at + 4, parent: "LI" }),
  "between two items": (at) => ({ shapes: [list(at, at + 8, [item(at, at + 2, p(at)), item(at + 6, at + 8, p(at + 6))])], run: at + 4, parent: "LI" }),
  "card": (at) => ({
    shapes: [{ tag: "div", line: at, end: at + 8, cls: "myst-card", children: [
      { tag: "div", line: at, end: at }, { tag: "div", cls: "myst-grid-card-body", children: [p(at + 1), p(at + 7)] }] }],
    run: at + 4, parent: "DIV",
  }),
  "list inside an admonition": (at) => ({ shapes: [note(at, at + 8, list(at + 2, at + 8, [item(at + 2, at + 8, p(at + 2), p(at + 8))]))], run: at + 5, parent: "LI" }),
};

function add(harness, shape, parent = harness.previewContent) {
  const mapped = shape.line !== undefined;
  const element = new RuntimeElement(mapped ? {
    "data-sphinx-preview-document": "file:///active.md",
    "data-sphinx-source-end-line": String(shape.end),
    "data-sphinx-source-file": "/workspace/active.md",
    "data-sphinx-source-line": String(shape.line),
  } : {}, harness.windowState, 100 + (shape.line ?? 0), 40, shape.tag);
  if (shape.cls) element.className = shape.cls;
  parent.appendChild(element);
  if (mapped) harness.mappings.push(element);
  for (const child of shape.children ?? []) add(harness, child, element);
}

function page(script, row, runs, editMode) {
  const harness = createRuntimeHarness({ savedState: { editMode }, runtimeScript: script });
  const wanted = [];
  const lines = Array.from({ length: runs }, (_, index) => {
    const { shapes, run, parent } = ROWS[row](200 + index * 20);
    shapes.forEach((shape) => add(harness, shape));
    wanted.push(parent);
    return run;
  });
  // A page with no run keeps the blocks and has no list.
  if (runs > 0) {
    harness.previewContent.appendChild(new RuntimeElement(
      { "data-okf-blank-runs": lines.map((line) => `${line}-${line}`).join(" "), hidden: "" }, harness.windowState, 0, 0, "div"));
  }
  return { harness, wanted };
}

const blocksOf = (harness) => harness.createdElements.filter((element) =>
  element.className.split(" ").includes("sphinx-preview-blank-lines") && !element.removed);
const scans = (harness, action) => {
  const before = harness.counters.mappedBlockQueries;
  action();
  return harness.counters.mappedBlockQueries - before;
};

function count(script, row, runs) {
  const { harness, wanted } = page(script, row, runs, true);
  harness.editModeButton.dispatch("click");
  harness.editModeButton.dispatch("click");
  const placed = blocksOf(harness);
  if (placed.length !== runs) throw new Error(`${row}: ${placed.length} blocks for ${runs} runs`);
  placed.forEach((block, index) => {
    if (block.parentElement.tagName !== wanted[index]) throw new Error(`${row}: block ${index} in ${block.parentElement.tagName}, not ${wanted[index]}`);
  });
  return {
    placement: scans(harness, () => harness.previewContent.dispatch("toggle")),
    render: scans(harness, () => harness.dispatchMessage(patchMessage())),
  };
}

for (const [side, root] of [["before (base)", base], ["after (head)", head]]) {
  const script = load(root, "runtimeHarness.js").pageRuntimeScript();
  console.log(`\n${side}`);
  console.log("| row | placement 5 | placement 50 | render 5 | render 50 |");
  for (const row of Object.keys(ROWS)) {
    const five = count(script, row, 5);
    const fifty = count(script, row, 50);
    console.log(`| ${row} | ${five.placement} | ${fifty.placement} | ${five.render} | ${fifty.render} |`);
  }
  // C5: refresh with no run, and with edit mode off (the `toggle` listener calls refresh and nothing else).
  for (const [what, runs, editMode] of [["no run, edit mode on", 0, true], ["5 runs, edit mode off", 5, false]]) {
    const { harness } = page(script, "quote", runs || 5, editMode);
    const bare = runs ? harness : page(script, "quote", 0, editMode).harness;
    console.log(`${what}: scans of one refresh = ${scans(bare, () => bare.previewContent.dispatch("toggle"))}`);
  }
}
