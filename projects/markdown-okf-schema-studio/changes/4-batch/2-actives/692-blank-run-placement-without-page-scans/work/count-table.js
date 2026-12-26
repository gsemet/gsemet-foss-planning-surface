// Counts the table of the CR-692 specification: the page scans (`harness.counters.mappedBlockQueries`)
// of one placement and of a whole content render, for 5 and 50 runs, each run in a container of its own.
//
// Usage: node count-table.js <worktree> <base ref>
// Needs `npx tsc -p .` in the worktree (the harness is read from its out/ folder). "after" bundles the
// page from the worktree's sources; "before" takes blankLines.ts and blankRunHosts.ts from <base ref>.
"use strict";
const path = require("node:path");
const { execFileSync } = require("node:child_process");

const [root, baseRef] = process.argv.slice(2);
const fromRoot = (...parts) => require(path.join(path.resolve(root), ...parts));
const { createRuntimeHarness, pageRuntimeScript, RuntimeElement } = fromRoot("out", "test", "page", "runtimeHarness.js");
const { patchMessage } = fromRoot("out", "test", "page", "runtimeTestSupport.js");
const { pageBundleOptions } = fromRoot("scripts", "page-bundle.mjs");
const { highlightLanguageNames } = fromRoot("out", "src", "core", "render", "highlight.js");
const { buildSync, build } = fromRoot("node_modules", "esbuild");

const CHANGED = ["src/page/features/blankLines.ts", "src/page/features/blankRunHosts.ts"];

async function baseBundle() {
  const options = pageBundleOptions({ highlightLanguages: highlightLanguageNames(), minify: false });
  const fromBase = {
    name: "base-sources",
    setup(builder) {
      builder.onLoad({ filter: /blank(Lines|RunHosts)\.ts$/ }, (args) => {
        const file = CHANGED.find((candidate) => path.resolve(root, candidate) === path.resolve(args.path));
        if (!file) return undefined;
        const contents = execFileSync("git", ["-C", root, "show", `${baseRef}:${file}`], { encoding: "utf8" });
        return { contents, loader: "ts" };
      });
    },
  };
  const result = await build({
    ...options,
    define: { ...options.define, STUDIO_ZONE_MARGIN_VIEWPORTS: "1000" },
    plugins: [...(options.plugins ?? []), fromBase],
    absWorkingDir: path.resolve(root),
    write: false,
    logLevel: "silent",
  });
  return result.outputFiles[0].text;
}

const p = (line) => ({ tag: "p", line, end: line });
const list = (line, end, items) => ({ tag: "ul", line, end, children: items });
const item = (line, end, ...children) => ({ tag: "li", line, end, children });
const admonition = (line, end, ...children) => ({
  tag: "aside", line, end, className: "admonition note", children: [{ tag: "p", className: "admonition-title" }, ...children],
});

// Each row: the shapes and the run of the container that starts at line `at`.
const ROWS = {
  "top level": (at) => ({ shapes: [p(at), p(at + 8)], run: at + 4 }),
  "quote": (at) => ({ shapes: [{ tag: "blockquote", line: at, end: at + 8, children: [p(at), p(at + 8)] }], run: at + 4 }),
  "admonition": (at) => ({ shapes: [admonition(at, at + 8, p(at + 1), p(at + 7))], run: at + 4 }),
  "list item": (at) => ({ shapes: [list(at, at + 8, [item(at, at + 8, p(at), p(at + 8))])], run: at + 4 }),
  "between two items": (at) => ({
    shapes: [list(at, at + 8, [item(at, at + 2, p(at)), item(at + 6, at + 8, p(at + 6))])], run: at + 4,
  }),
  "card": (at) => ({
    shapes: [{
      tag: "div", line: at, end: at + 8, className: "myst-card", children: [
        { tag: "div", line: at, end: at }, { tag: "div", className: "myst-grid-card-body", children: [p(at + 1), p(at + 7)] },
      ],
    }],
    run: at + 4,
  }),
  "list inside an admonition": (at) => ({
    shapes: [admonition(at, at + 8, list(at + 2, at + 8, [item(at + 2, at + 8, p(at + 2), p(at + 8))]))], run: at + 5,
  }),
};

function addShape(harness, shape, parent = harness.previewContent) {
  const mapped = shape.line !== undefined;
  const element = new RuntimeElement(mapped ? {
    "data-sphinx-preview-document": "file:///active.md",
    "data-sphinx-source-end-line": String(shape.end ?? shape.line),
    "data-sphinx-source-file": "/workspace/active.md",
    "data-sphinx-source-line": String(shape.line),
  } : {}, harness.windowState, 100 + (shape.line ?? 0), 40, shape.tag);
  if (shape.className) element.className = shape.className;
  parent.appendChild(element);
  if (mapped) harness.mappings.push(element);
  for (const child of shape.children ?? []) addShape(harness, child, element);
}

function count(script, row, runs) {
  const harness = createRuntimeHarness({ savedState: { editMode: true }, runtimeScript: script });
  const lines = Array.from({ length: runs }, (_, index) => {
    const { shapes, run } = ROWS[row](200 + index * 20);
    shapes.forEach((shape) => addShape(harness, shape));
    return run;
  });
  const hidden = new RuntimeElement(
    { "data-okf-blank-runs": lines.map((line) => `${line}-${line}`).join(" "), hidden: "" }, harness.windowState, 0, 0, "div");
  harness.previewContent.appendChild(hidden);
  harness.editModeButton.dispatch("click");
  harness.editModeButton.dispatch("click");
  const blocks = () => harness.createdElements.filter((element) =>
    element.className.split(" ").includes("sphinx-preview-blank-lines") && !element.removed).length;
  if (blocks() !== runs) throw new Error(`${row}: ${blocks()} blocks for ${runs} runs`);
  const scans = (action) => {
    const before = harness.counters.mappedBlockQueries;
    action();
    return harness.counters.mappedBlockQueries - before;
  };
  return {
    placement: scans(() => harness.previewContent.dispatch("toggle")),
    render: scans(() => harness.dispatchMessage(patchMessage())),
  };
}

(async () => {
  const sides = { before: await baseBundle(), after: pageRuntimeScript() };
  for (const [side, script] of Object.entries(sides)) {
    console.log(`\n${side}${side === "before" ? ` (${baseRef})` : ""}`);
    console.log("| Where the runs are | One placement, 5 runs | One placement, 50 runs | Whole content render, 5 runs | Whole content render, 50 runs |");
    console.log("| --- | --- | --- | --- | --- |");
    for (const row of Object.keys(ROWS)) {
      const five = count(script, row, 5);
      const fifty = count(script, row, 50);
      console.log(`| ${row} | ${five.placement} | ${fifty.placement} | ${five.render} | ${fifty.render} |`);
    }
  }
})();
