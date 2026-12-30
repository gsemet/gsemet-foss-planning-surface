// Known gap 4: search small texts (a list, a footnote definition and a (x)= line) for the two stated faults:
// the sample takes the label, or the sample goes further down than the end of the list.
const { head } = require("./lib");
const { renderMyst } = head.m("core/render/mystRenderer");
const AFTER = ["", "(x)=", "  (x)=", "[^1]: n", "  [^1]: n", "    more", "lazy", "# Head", "- b"];
const found = { takes: [], further: [] };
(async () => {
  const seqs = [[]];
  for (let len = 0; len < 4; len += 1) for (const s of seqs.filter((q) => q.length === len)) for (const l of AFTER) seqs.push([...s, l]);
  for (const s of seqs) {
    if (!s.some((l) => l.includes("(x)=")) || !s.some((l) => l.includes("[^1]"))) continue;
    const value = ["x[^1]", "", "- aa", ...s, "", "Zed."].join("\n");
    const at = value.indexOf("- aa") + 3;
    const r = head.apply("mermaid", value, at, at);
    const html = (await renderMyst(r.result)).html;
    if (/<figure[^>]*\bid="x"/.test(html)) { if (found.takes.length < 3) found.takes.push(r.result); }
    // Further than the end of the list: the sample lands after a paragraph or heading that the list does not hold.
    const list = html.indexOf("</ul>"), fig = html.indexOf("<figure");
    if (list !== -1 && fig > list && /<(h1|p)\b/.test(html.slice(list, fig)) && found.further.length < 3) found.further.push(r.result);
  }
  console.log(JSON.stringify(found, null, 1));
})();
