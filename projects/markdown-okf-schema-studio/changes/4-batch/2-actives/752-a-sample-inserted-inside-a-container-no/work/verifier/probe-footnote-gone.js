// Known gap 3: does the footnote itself stay in the preview once a sample follows the indented label?
const { base, head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const notes = async (s) => {
  const html = (await renderMyst(s)).html;
  const section = html.match(/<section data-footnotes[\s\S]*<\/section>/);
  return section ? "footnote section: " + JSON.stringify(section[0].replace(/<[^>]+>/g, "").replace(/\s+/g, " ").trim()) : "NO footnote section";
};
(async () => {
  for (const marked of [
    "x[^1]\n\n[^1]: a no‸te\n    (x)=\n# Head\n",
    "x[^1]\n\n[^1]: a no‸te\n    (x)=\n\nZed.\n",
    "x[^1]\n\n[^1]: a no‸te\n\n    second paragraph\n    (x)=\n\nZed.\n",
    "x[^1]\n\n[^1]: a no‸te\n\n# Head\n",
  ]) {
    const { value, start } = parse(marked);
    console.log(JSON.stringify(marked), "\n  without sample ->", await notes(value));
    for (const [id, arg] of [["mermaid"], ["math", "display"], ["table", "2x2"], ["details"]]) {
      for (const [n, side] of [["base", base], ["head", head]]) console.log(`  ${n} ${id} -> ${await notes(side.apply(id, value, start, start, arg).result)}`);
    }
    console.log(`  head writes at ${place(head, "mermaid", undefined, marked)}`);
  }
})();
