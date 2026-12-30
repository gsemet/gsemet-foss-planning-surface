// The PR body's Known gaps and new row at the head (and base). § = where the edit is written.
const { base, head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const clean = async (s) => (await renderMyst(s)).html.replace(/ data-(?:okf-footnote-|end-|okf-label-)?line="\d+"/g, "").replace(/\n+/g, "\n").replace(/<figure[\s\S]*?<\/figure>/g, "<figure SAMPLE/>").replace(/<span class="okf-anchor"[^>]*><\/span>/g, "<anchor/>");
const both = (name, marked, id = "mermaid", arg) => console.log(`${name} [${id}] ${JSON.stringify(marked)}\n  base ${place(base, id, arg, marked)}\n  head ${place(head, id, arg, marked)}`);
const full = async (name, marked, id = "mermaid", arg) => {
  const { value, start, end } = parse(marked);
  console.log(`${name} [${id}] ${JSON.stringify(marked)}\n  without html ${JSON.stringify(await clean(value))}`);
  for (const [n, side] of [["base", base], ["head", head]]) {
    const r = side.apply(id, value, start, end, arg).result;
    console.log(`  ${n} text ${JSON.stringify(r)}\n  ${n} html ${JSON.stringify(await clean(r))}`);
  }
};
(async () => {
  console.log("== new row: the label line, and the block it names");
  both("from the label line under a list", "- a\n(x‸)=\n# Head\n\nZed.\n");
  both("from the named block under a list", "- a\n(x)=\n# He‸ad\n\nZed.\n");
  both("from the block above", "- a‸a\n(x)=\n# Head\n\nZed.\n");
  both("from the table above, label last", "| a |\n| - |\n| b‸b |\n(x)=\n");

  console.log("\n== gap 1: a line shaped like a label that the preview does not accept");
  for (const b of ["- a‸a", "> a‸a"]) both("caret above, text follows", `${b}\n(x y)=\nZed.\n`);
  for (const b of ["- aa", "> aa"]) both("caret on the line", `${b}\n(x ‸y)=\n# Head\n\nZed.\n`);
  both("caret on the line, under a table", "| a |\n| - |\n| b |\n(x ‸y)=\n# Head\n\nZed.\n");
  both("alone, from that line", "(x ‸y)=\n\n# Head\n\nZed.\n");
  for (const t of ["Term\n: de‸f\n(x y)=\n# Head\n", "Term\n: de‸f\n(x, y)=\n\nZed.\n"]) both("definition list", t);

  console.log("\n== gap 2: table actions on a table with a label line directly under it");
  for (const id of ["htmlTable", "tableCaption", "table"]) await full("label under table", "| a |\n| - |\n| b‸b |\n(x)=\n# Head\n", id, id === "table" ? "2x2" : undefined);
  for (const id of ["htmlTable", "tableCaption"]) await full("no label (control)", "| a |\n| - |\n| b‸b |\n\n# Head\n", id);

  console.log("\n== gap 3: a label line indented into a footnote");
  await full("footnote", "x[^1]\n\n[^1]: a no‸te\n    (x)=\n# Head\n");
  await full("footnote, blank before heading", "x[^1]\n\n[^1]: a no‸te\n    (x)=\n\nZed.\n");
  console.log("\n== label indented into a list item (stays with the block)");
  await full("list item", "- one t‸wo\n  (x)=\n# Head\n");
})();
