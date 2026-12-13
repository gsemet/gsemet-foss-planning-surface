// The rows of the PR's deliverables table in more containers: a paragraph directly followed by `$$`, a tight
// two-line item, a table without outer pipes, an indented heading, a final backslash, a footnote word.
const MATH = "plain words\n$$\nx = 1\n$$\n";
const tab = (b) => "::::{tab-set}\n:::{tab-item} A\n" + b + ":::\n:::{tab-item} B\nother tab\n:::\n::::\n\nAfter.\n";
const note = (b) => ":::{note}\nintro text\n\n" + b + ":::\n";
const card = (b) => ":::{card} Title\nintro text\n\n" + b + ":::\n";
const warn = (b) => ":::{warning}\nintro text\n\n" + b + ":::\n";
const alert = (b) => "> [!NOTE]\n" + b.trimEnd().split("\n").map((l) => (l ? "> " + l : ">")).join("\n") + "\n";
const ITEM = "- first words here\n  and second line\n- two\n";
const BARE = "Alpha | Beta\n--- | ---\none | plain\n";
const SLASH = "some plain words here\\\n";
const out = [];
for (const [c, wrap] of [["top", (b) => b], ["tab", tab], ["note", note], ["card", card], ["warning", warn], ["alert", alert]]) {
  out.push([`math-${c}`, wrap(MATH), { word: "words" }]);
  out.push([`item-${c}`, wrap(ITEM), { word: "second" }]);
  out.push([`bare-${c}`, wrap(BARE), { word: "plain" }]);
  out.push([`slash-${c}`, wrap(SLASH), { word: "plain" }]);
}
module.exports = out;
