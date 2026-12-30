// A (x)= line written directly under a block, caret in the block: where the sample goes and what carries the label.
const { base, head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const SHAPES = [
  "- a‸a\n(x)=\n\n# Head\n",
  "- a‸a\n(x)=\n# Head\n",
  "- a‸a\n(x)=\n\nZed.\n",
  "> a‸a\n(x)=\n\nZed.\n",
  "a‸a\n(x)=\n\nZed.\n",
  "- a‸a\n\n(x)=\n\nZed.\n",
  "- a‸a\n(x)=\n[^1]: n\n\nZed.\n\nx[^1]\n",
  "- a‸a\n[^1]: n\n(x)=\n\nZed.\n\nx[^1]\n",
  "[^1]: n‸n\n(x)=\n\nZed.\n\nx[^1]\n",
  "Term\n: de‸f\n(x)=\n\nZed.\n",
  "| a |\n| - |\n| b‸b |\n(x)=\n\nZed.\n",
  "- a‸a\n% c\n\nZed.\n",
];
const who = (h) => { const m = h.match(/<([a-z0-9]+)[^>]*\bid="x"[^>]*>([^<]{0,20})/); return m ? `<${m[1]}> ${JSON.stringify(m[2])}` : "(none)"; };
(async () => {
  for (const s of SHAPES) {
    const { value, start } = parse(s);
    console.log(JSON.stringify(s));
    console.log(`  label without sample: ${who((await renderMyst(value)).html)}`);
    for (const [n, side] of [["base", base], ["head", head]]) {
      console.log(`  ${n} -> ${place(side, "mermaid", undefined, s)}\n       label: ${who((await renderMyst(side.apply("mermaid", value, start, start).result)).html)}`);
    }
  }
})();
