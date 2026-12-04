// The containers the real-selection probe could not select in: placement from the table's own text.
const path = require("path");
const root = process.cwd();
const { renderMyst } = require(path.join(root, "out/src/core/render/mystRenderer.js"));
const { planNewThread } = require(path.join(root, "out/src/core/comments/inFilePlacement.js"));
const LT = ":::{list-table}\n* - Alpha\n  - Beta\n* - Gamma\n  - Delta words\n:::";
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "x" }] };
(async () => {
  for (const open of ["::::{admonition} T\n:class: dropdown", "::::{note}\n:class: dropdown", "::::{container}", "::::{highlights}", "::::{compound}", "::::{exercise}", "::::{prf:theorem} T", "::::{prf:proof}", "::::{dropdown} T"]) {
    const source = `Intro.\n\n${open}\n${LT}\n::::\n\nAfter.\n`;
    const { html } = await renderMyst(source);
    const table = /<table[^>]*>[\s\S]*?<\/table>/.exec(html);
    if (!table) { console.log(JSON.stringify(open), "no table rendered:", JSON.stringify(html.slice(0, 200))); continue; }
    const line = Number(/data-line="(\d+)"/.exec(table[0])?.[1] ?? /data-source-line="(\d+)"/.exec(table[0])?.[1]);
    const text = table[0].replace(/<[^>]+>/g, "");
    const at = text.indexOf("words");
    const first = open.split("\n").length + 3;
    const edge = (offset) => ({ line: first, endLine: first + 5, text, offset });
    const placed = await planNewThread(source, { kind: "range", start: edge(at), end: edge(at + 5) }, THREAD);
    const written = "edits" in placed ? require(path.join(root, "out/src/core/edits/textEdit.js")).applyTextEdits(source, placed.edits) : "";
    console.log(JSON.stringify(open), written.includes("Delta <!-- COMMENT:t_1:start -->words") ? "exact" : "widened or refused", line || "");
  }
})();
