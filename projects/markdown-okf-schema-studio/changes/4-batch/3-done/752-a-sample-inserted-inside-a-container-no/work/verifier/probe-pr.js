// The PR body's Deliverables, Changes and Known gaps, at the head and on the base. § = where the edit is written.
const { base, head, parse, place } = require("./lib");
const both = (name, marked, id = "mermaid", arg) => console.log(`${name} [${id}]\n  base ${place(base, id, arg, marked)}\n  head ${place(head, id, arg, marked)}`);
const full = (name, marked, id = "mermaid", arg) => {
  const { value, start, end } = parse(marked);
  console.log(`${name} [${id}]\n  base ${JSON.stringify(base.apply(id, value, start, end, arg).result)}\n  head ${JSON.stringify(head.apply(id, value, start, end, arg).result)}`);
};
const { renderMyst } = head.m("core/render/mystRenderer");
const show = async (s) => (await renderMyst(s)).html.replace(/ data-(?:okf-footnote-|end-)?line="\d+"/g, "").replace(/\n+/g, "\n");
const render = async (name, side, marked, id, arg) => {
  const { value, start, end } = parse(marked);
  const out = side.apply(id, value, start, end, arg).result;
  console.log(`${name} [${id}]\n  text ${JSON.stringify(out)}\n  html ${JSON.stringify(await show(out))}`);
};

(async () => {
  console.log("== Deliverables example");
  full("example", "- one\n- tw‸o\n- three");
  console.log("\n== Deliverables table: directives, labels, details");
  both("note body paragraph", ":::{note}\nin the no‸te\n\nsecond\n:::");
  both("note body list", ":::{note}\n- a‸a\n- bb\n\ntail\n:::");
  both("card body", ":::{card} Title\nbo‸dy\n\nmore\n:::");
  both("tab body", "::::{tab-set}\n:::{tab-item} One\nbo‸dy\n:::\n::::");
  both("opening line", ":::{no‸te}\nbody\n:::");
  both("option line", "```{note}\n:class: ti‸p\nbody\n```");
  both("closing line", ":::{note}\nbody\n:‸::");
  both("data directive list-table", "```{list-table}\n* - a‸a\n  - bb\n```\n\ntail");
  both("data directive csv/toctree", "```{toctree}\n:maxdepth: 2\n\nin‸dex\n```\n\ntail");
  both("label line", "(my-la‸bel)=\n# Title\n\ntail");
  both("block a label names", "(lbl)=\n- on‸e\n- two\n\ntail");
  both("details summary", "<details>\n<summary>Sum‸mary</summary>\n\nContent\n\n</details>\n\ntail");
  both("details closing tag", "<details>\n<summary>S</summary>\n\nContent\n\n</det‸ails>\n\ntail");
  both("details content", "<details>\n<summary>S</summary>\n\nCont‸ent\n\n</details>\n\ntail");
  both("directive inside a list (autonomous decision)", "- item\n\n  :::{note}\n  te‸xt\n  :::\n- two\n\ntail");
  both("directive inside a quote", "> :::{note}\n> te‸xt\n> :::\n> more\n\ntail");

  console.log("\n== Changes: before the first character of the whole block, tables included");
  for (const [n, t] of [["pipe table", "‸| a |\n| - |\n| 1 |"], ["HTML table", "‸<table>\n<tr><td>a</td></tr>\n</table>"], ["list-table", "‸```{list-table}\n* - a\n```"]])
    for (const [id, arg] of [["table", "2x2"], ["htmlTable"], ["tableCaption"], ["mermaid"]]) if (!(n === "pipe table" && id !== "table" && id !== "mermaid")) both("before " + n, t, id, arg);

  console.log("\n== Changes: comment line, +++ break, rule, front matter");
  both("% comment", "text\n\n% a com‸ment\n\ntail"); both("+++", "text\n\n++‸+\n\ntail"); both("rule", "text\n\n*‸**\n\ntail"); both("front matter", "---\nti‸tle: a\n---\n\ntail");

  console.log("\n== Changes: indented table of a list item, rendered");
  const T = "- item\n\n  | a |\n  | - |\n  | b‸b |\n\n- last";
  await render("html convert head", head, T, "htmlTable"); await render("html convert base", base, T, "htmlTable");
  await render("caption head", head, T, "tableCaption"); await render("caption base", base, T, "tableCaption");

  console.log("\n== Changes: ::: with no directive name");
  console.log(await show(":::\n- a\n- b\n:::"));
  both("nameless fence", ":::\nco‸de\n:::");

  console.log("\n== Known gap 1: the box holds one item only");
  full("item box", "- tw‸o");
  full("alert paragraph box", "in the al‸ert");
  console.log("\n== Known gap 2: same-fence sample inside a directive body");
  await render("admonition in :::{note}, head", head, ":::{note}\nte‸xt\n\nafter\n:::", "admonition", "note");
  await render("mermaid in ```{note}, head", head, "```{note}\nte‸xt\n\nafter\n```", "mermaid");
  await render("mermaid in ```{note}, base", base, "```{note}\nte‸xt\n\nafter\n```", "mermaid");
  console.log("\n== Known gap 3: multi-line reference definition under a label");
  for (const t of ["(lbl)=\n[ref]:\n  http://x.org\n# Head‸ing", "(l‸bl)=\n[ref]:\n  http://x.org\n# Heading", "(lbl)=\n[ref]: http://x.org\n  \"Ti‸tle\n  more\"\n# Heading"]) both("multi-line ref", t);
})();
