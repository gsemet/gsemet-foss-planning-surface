// Run from a compiled tree: node --import ./scripts/register-myst-patches.mjs <this file>
// A comment after a line that ends in a literal backslash: written source and highlighted text.
const root = process.cwd().replace(/\\/g, "/");
const { planNewThread } = require(`${root}/out/src/core/comments/inFilePlacement.js`);
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const { applyTextEdits } = require(`${root}/out/src/core/edits/textEdit.js`);

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "A", createdAt: "2026-12-04T10:00:00.000Z", body: "x" }] };
const B = String.fromCharCode(92);
const CASES = {
  listTable: [`:::{list-table}\n* - x\n  - y${B}\n* - two\n  - z\n:::\n`, "two"],
  listTableFirst: [`:::{list-table}\n* - x${B}\n  - two\n:::\n`, "two"],
  pipeRow: [`| A | B |\n| --- | --- |\n| x | y${B} |\n| two | z |\n`, "two"],
  item: [`- one${B}\n- two words\n`, "two"],
};

(async () => {
  for (const [name, [source, from]] of Object.entries(CASES)) {
    const start = source.indexOf(from);
    const placed = await planNewThread(source, { kind: "offsets", start, end: start + from.length }, THREAD);
    if (placed.refused) {
      console.log(`${name}: REFUSED`);
      continue;
    }
    const after = applyTextEdits(source, placed.edits);
    const written = after.replace(/(\r?\n)<!-- COMMENT:t_1:thread[\s\S]*?-->(\r?\n)?/, "$1{thread}$2");
    const { html } = await renderMyst(after);
    const between = /data-okf-comment-start="t_1"[^>]*><\/\w+>([\s\S]*?)<(?:span|div)\b[^>]*data-okf-comment-end="t_1"/.exec(html)?.[1];
    console.log(`${name}: ${JSON.stringify(written.replace(/<!-- COMMENT:t_1:(start|end) -->/g, (_, side) => side === "start" ? "[[" : "]]"))}`);
    console.log(`    shows ${JSON.stringify(between?.replace(/<[^>]*>/g, ""))}`);
  }
})();
