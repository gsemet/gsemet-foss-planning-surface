// The failing case in full: the text written and the HTML, list and table, several actions.
const { head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const h = async (s) => (await renderMyst(s)).html.replace(/ data-(?:okf-footnote-|end-|okf-label-)?line="\d+"/g, "").replace(/\n+/g, "\n");
(async () => {
  for (const s of ["- a‸a\n(x)=\n# Head\n", "| a |\n| - |\n| b‸b |\n(x)=\n# Head\n"]) {
    const { value, start } = parse(s);
    console.log(JSON.stringify(s), "\n  html without sample:", JSON.stringify(await h(value)));
    const out = head.apply("mermaid", value, start, start).result;
    console.log("  head text:", JSON.stringify(out), "\n  html with sample:", JSON.stringify((await h(out)).slice(0, 420)));
    for (const [id, arg] of [["math", "display"], ["details"], ["table", "2x2"], ["card"]]) console.log(`  ${id} -> ${place(head, id, arg, s)}`);
  }
})();
