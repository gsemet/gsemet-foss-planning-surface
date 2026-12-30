// Known gap 4 rendered: which element carries the label before and after the sample.
const { head, parse, place } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const SHAPES = [
  "x[^1]\n\n- a‸a\n\n  (x)=\n[^1]: note\n\n# Head\n",
  "x[^1]\n\n- a‸a\n\n  [^1]: note\n\n      (x)=\n\n# Head\n",
  "x[^1]\n\n- a‸a\n\n[^1]: note\n\n  (x)=\n\n# Head\n",
  "x[^1]\n\n(x)=\n[^1]: no‸te\n- item\n\ntail\n",
  "x[^1]\n\n- a‸a\n  (x)=\n  [^1]: note\n- b\n\ntail\n",
];
const tags = (h) => (h.match(/<[a-z0-9]+[^>]*\bid="x"[^>]*>[^<]{0,30}/g) || ["(no id x)"]).join(" ; ");
(async () => {
  for (const s of SHAPES) {
    const { value, start } = parse(s);
    const out = head.apply("mermaid", value, start, start).result;
    console.log(`${JSON.stringify(s)}\n  head -> ${place(head, "mermaid", undefined, s)}`);
    console.log(`  label without sample: ${tags((await renderMyst(value)).html)}\n  label with sample:    ${tags((await renderMyst(out)).html)}`);
  }
})();
