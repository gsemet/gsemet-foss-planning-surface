// The sweep's "takes the label" shapes, with and without their footnote definition, head and base.
const { base, head } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const tags = async (s) => ((await renderMyst(s)).html.match(/<([a-z0-9]+)[^>]*\bid="x"/) || [, "none"])[1];
(async () => {
  for (const lines of [["- aa", "[^1]: n", "  (x)="], ["- aa", "  (x)=", "    more", "[^1]: n"], ["- aa", "  (x)=", "    more", "  [^1]: n"], ["- aa", "  (x)=", "    more"]]) {
    const value = [...(lines.some((l) => l.includes("[^1]")) ? ["x[^1]", ""] : []), ...lines, "", "Zed."].join("\n");
    const at = value.indexOf("- aa") + 3;
    console.log(JSON.stringify(value), `without sample: <${await tags(value)}>`);
    for (const [n, side] of [["base", base], ["head", head]]) {
      const out = side.apply("mermaid", value, at, at).result;
      console.log(`  ${n}: <${await tags(out)}> ${JSON.stringify(out.replace(/```mermaid[\s\S]*?```/, "SAMPLE"))}`);
    }
  }
})();
