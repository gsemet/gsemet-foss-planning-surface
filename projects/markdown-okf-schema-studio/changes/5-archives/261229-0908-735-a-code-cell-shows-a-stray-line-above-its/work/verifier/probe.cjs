// Verifier probe: renders the Verifier's own inputs with the base and head renderers and compares.
// Usage (cwd = head worktree): node --import ./scripts/register-myst-patches.mjs <this> <headRoot> <baseRoot>
const path = require("node:path");

const [headRoot, baseRoot] = process.argv.slice(2);
const load = (root) => require(path.join(root, "out/src/core/render/mystRenderer.js")).renderMyst;
const head = load(headRoot);
const base = load(baseRoot);

const F = "```";
const cell = `${F}{code-cell} python\nprint(1)\n${F}`;
const pre = (first, next, text) => text.split("\n").map((l, i) => `${i ? next : first}${l}`).join("\n");

// Containers of the specification ("What happens today"), plus C3 and C4 inputs.
const cases = {
  "root (source at the top of the spec)": cell,
  "note": `:::{note}\n${cell}\n:::`,
  "quote": pre("> ", "> ", cell),
  "list item": pre("- ", "  ", cell),
  "GitHub alert": `> [!NOTE]\n${pre("> ", "> ", cell)}`,
  "context tags": `<context>\n\n${cell}\n\n</context>`,
  "context tags, no blank line": `<context>\n${cell}\n</context>`,
  "after a root +++": `a\n\n+++\n\n${cell}`,
  "card": `:::{card} T\n${cell}\n:::`,
  "grid card": `::::{grid}\n:::{grid-item-card} T\n${cell}\n:::\n::::`,
  "tab": `::::{tab-set}\n:::{tab-item} A\n${cell}\n:::\n::::`,
  "dropdown": `:::{dropdown} T\n${cell}\n:::`,
  "footnote": `x[^1]\n\n[^1]: n\n\n${pre("    ", "    ", cell)}`,
  "definition": `Term\n: d\n\n${pre("  ", "  ", cell)}`,
  "two cells in a note": `:::{note}\n${cell}\n\n${cell}\n:::`,
  "C3 written +++ after a cell in a note": `:::{note}\n${cell}\n+++\nb\n:::`,
  "C3 written +++ naming the kind": `:::{note}\na\n+++ {"kind": "notebook-code"}\nb\n:::`,
  "C4 +++ in the code of a cell": `${F}{code-cell} python\na = 1\n+++\nb = 2\n${F}`,
  "code-block (no cell)": `${F}{code-block} python\nprint(1)\n${F}`,
  "written +++ in a quote (stays text)": "> a\n> +++\n> b",
  "root +++ (no text)": "a\n\n+++\n\nb",
  "card footer separator": ":::{card} T\nbody\n+++\nfoot\n:::",
};

// A paragraph whose whole text starts with +++, as the preview writes one.
const stray = (html) => [...html.matchAll(/<p\b[^>]*>\s*(\+\+\+[^<]*)<\/p>\s*/gu)];
const count = (html, needle) => html.split(needle).length - 1;

(async () => {
  for (const [name, source] of Object.entries(cases)) {
    const a = (await base(source)).html;
    const b = (await head(source)).html;
    const sa = stray(a).map((m) => m[1]);
    const sb = stray(b).map((m) => m[1]);
    // The base HTML with the extra paragraphs removed must be the head HTML.
    let expected = a;
    for (let extra = sa.length - sb.length; extra > 0; extra -= 1) expected = expected.replace(/<p\b[^>]*>\s*\+\+\+<\/p>\s*/u, "");
    console.log([
      name,
      `base +++ paragraphs=${sa.length}`,
      `head +++ paragraphs=${sb.length}${sb.length ? ` ${JSON.stringify(sb)}` : ""}`,
      `head pre=${count(b, "<pre")}`,
      `head output notes=${count(b, "myst-code-cell-output")}`,
      a === b ? "HTML identical" : expected.replace(/\s+/gu, "") === b.replace(/\s+/gu, "") ? "HTML differs only by the removed paragraph" : "HTML DIFFERS otherwise",
    ].join(" | "));
  }
  // C5: a cell in an included document.
  const options = (part) => ({ sourcePath: "/doc/main.md", resolveInclude: () => ({ path: "/doc/part.md", source: part }) });
  for (const [name, part] of [["included cell", cell], ["included cell in a note", `:::{note}\n${cell}\n:::`]]) {
    for (const directive of ["include"]) {
      const source = `${F}{${directive}} part.md\n${F}`;
      const a = (await base(source, options(part))).html;
      const b = (await head(source, options(part))).html;
      console.log(`${name} | base +++ paragraphs=${stray(a).length} | head +++ paragraphs=${stray(b).length} | head pre=${count(b, "<pre")} | head output notes=${count(b, "myst-code-cell-output")}`);
    }
  }
})();
