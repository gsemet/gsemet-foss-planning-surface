// The same label fault inside a directive body, whose box holds the whole directive.
const { base, head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
(async () => {
  for (const s of [":::{note}\n- a‸a\n(x)=\n\nZed.\n:::\n", ":::{note}\n- a‸a\n(x)=\n## Head\n:::\n"]) {
    const { value, start } = parse(s);
    const id = async (t) => ((await renderMyst(t)).html.match(/<([a-z0-9]+)[^>]*\bid="x"/) || [, "none"])[1];
    console.log(JSON.stringify(s), "label without sample: <" + await id(value) + ">");
    for (const [n, side] of [["base", base], ["head", head]]) console.log(`  ${n} -> ${place(side, "mermaid", undefined, s)} label: <${await id(side.apply("mermaid", value, start, start).result)}>`);
  }
})();
