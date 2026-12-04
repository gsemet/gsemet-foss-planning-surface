// Where a table directive's <figure> carries the source line (the page then takes it as one block).
const path = require("path");
const full = path.join(process.cwd(), "out/zz-r3base/core");
const nm = path.join(process.cwd(), "out/src/node-services/nodeFileSystem.js");
const { renderMyst } = require(path.join(full, "render/mystRenderer.js"));
const { rewriteSphinxHtml } = require(path.join(full, "security/html-sanitizer.js"));
const { ResourcePolicy } = require(path.join(full, "security/resource-policy.js"));
const previewHtml = async (source) => rewriteSphinxHtml((await renderMyst(source)).html, { outputRoot: process.cwd(), policy: new ResourcePolicy(require(nm).createNodeFileSystem(), []), nonce: "n", resolveResource: () => undefined, resolveNavigation: () => ({ kind: "blocked" }), sourceMapping: { sourceFile: "a.md", documentId: "d" } }).html;
const TABLES = {
  "list-table": ":::{list-table}\n* - Alpha\n  - words\n:::",
  "list-table titled": ":::{list-table} Title\n* - Alpha\n  - words\n:::",
  "table": ":::{table} Title\n| a |\n| - |\n| words |\n:::",
  "csv-table": ":::{csv-table}\na,words\n:::",
  "pipe table": "| a |\n| - |\n| words |",
};
const IN = {
  top: (t) => `${t}\n`,
  quote: (t) => t.split("\n").map((l) => `> ${l}`).join("\n") + "\n",
  alert: (t) => "> [!NOTE]\n" + t.split("\n").map((l) => `> ${l}`).join("\n") + "\n",
  "list item": (t) => "- item\n\n" + t.split("\n").map((l) => `  ${l}`).join("\n") + "\n",
};
for (const d of ["note", "tip", "hint", "important", "warning", "caution", "danger", "error", "attention", "seealso", "admonition} T", "dropdown} T", "versionadded} 1.0", "versionchanged} 1.0", "deprecated} 1.0", "topic} T", "sidebar} T", "margin", "div", "card", "epigraph", "pull-quote", "rubric} T", "figure", "line-block", "parsed-literal", "contents", "glossary"]) {
  const open = d.includes("}") ? `::::{${d}` : `::::{${d}}`;
  IN[d.replace(/\}.*/, "")] = (t) => `${open}\n${t}\n::::\n`;
}
(async () => {
  for (const [table, text] of Object.entries(TABLES)) {
    const on = [], off = [], none = [];
    for (const [name, wrap] of Object.entries(IN)) {
      const html = await previewHtml(wrap(text));
      if (!/<table/.test(html)) none.push(name);
      else if (/<figure\b[^>]*data-sphinx-source-line/.test(html)) on.push(name);
      else off.push(name);
    }
    console.log(`${table}\n  figure holds the line: ${on.join(", ") || "-"}\n  not: ${off.join(", ")}\n  no table: ${none.join(", ") || "-"}`);
  }
})();
