// "A start at the first character of a paragraph or list item right after a footnote definition":
// variants, by a page selection and by source offsets (a moved thread).
const FN = "x[^1]\n\n";
const defs = [["note", "[^1]: note\n"], ["words", "[^1]: The first note.\n"], ["heading", "[^1]: ## Title\n"]];
const out = [];
for (const [n, d] of defs) {
  for (const [kind, rest] of [["para", "plain words\n"], ["item", "- plain words\n- two\n"]]) {
    out.push([`${n}-blank-${kind}-page`, FN + d + "\n" + rest, { word: "plain" }]);
    out.push([`${n}-blank-${kind}-moved`, FN + d + "\n" + rest, { offsets: "plain" }]);
    if (n === "heading") out.push([`${n}-under-${kind}-page`, FN + d + rest, { word: "plain" }]);
  }
}
out.push(["words-blank-para-no-ref", "[^1]: The first note.\n\nplain words\n\nx[^1]\n", { word: "plain" }]);
out.push(["words-blank-in-note-page", FN + ":::{note}\n[^1]: The first note.\n\nplain words\n:::\n", { word: "plain" }]);
out.push(["words-blank-in-quote-page", "> x[^1]\n>\n> [^1]: The first note.\n>\n> plain words\n", { word: "plain" }]);
module.exports = out;
