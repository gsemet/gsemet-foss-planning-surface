// The sweep's alert and definition list cases: the HTML without the sample and with it (sample: mermaid).
const { base, head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const html = async (s) => (await renderMyst(s)).html.replace(/ data-(?:okf-footnote-|end-|okf-label-)?line="\d+"/g, "").replace(/\n+/g, "\n").replace(/<figure[\s\S]*?<\/figure>/g, "<figure SAMPLE/>");
(async () => {
  for (const s of ["> [!NOTE]\n> a‸a\n(x)=\n# Head\n", "> [!NOTE]\n> a‸a\n\n# Head\n", "> [!NOTE]\n> a‸a\n# Head\n", "> [!NOTE]\n> a‸a\n\nZed.\n",
    "> a‸a\n(x)=\n# Head\n", "Term\n: de‸f\n(x y)=\n# Head\n", "Term\n: de‸f\n(x y)=\n\nZed.\n"]) {
    const { value, start } = parse(s);
    console.log(JSON.stringify(s), "\n  without:", JSON.stringify(await html(value)));
    for (const [n, side] of [["base", base], ["head", head]]) {
      console.log(`  ${n} -> ${place(side, "mermaid", undefined, s)}\n  ${n} with:`, JSON.stringify(await html(side.apply("mermaid", value, start, start).result)));
    }
  }
})();
