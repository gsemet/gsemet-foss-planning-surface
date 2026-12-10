// Cases of the PR's Known gaps and of a sample of the limits the last docs commit added.
const IMG = '<img src="a.png" alt="alt text">';
const FN = "x[^1]\n\n";
const img = (from) => ({ from, img: true });
const tabs = (inner) => "::::{tab-set}\n:::{tab-item} A\n" + inner + ":::\n:::{tab-item} B\nother tab\n:::\n::::\n";
const MATH = "$$\nx = 1\n$$\n";
module.exports = [
  // Known gaps: heading that opens a tight item
  ["kg-heading-item-top", "- ## Title\n  plain words\n- second item\n\nAfter.\n", { word: "words" }],
  ["kg-heading-item-nested", "- zero item\n- one item\n  - ## Title\n    plain words\n- last item\n", { word: "words" }],
  ["kg-heading-item-in-note", ":::{note}\n- ## Title\n  plain words\n- second item\n:::\n", { word: "words" }],
  // Known gaps: tab item with $$ inside a note
  ["kg-tab-math-in-note", ":::::{note}\nintro text\n\n" + tabs("plain words\n\n" + MATH) + ":::::\n", { word: "words" }],
  ["kg-tab-math-tight-in-note", ":::::{note}\nintro text\n\n" + tabs("plain words\n" + MATH) + ":::::\n", { word: "words" }],
  ["kg-tab-math-top", tabs("plain words\n\n" + MATH), { word: "words" }],
  // Known gaps: img closing a tab item, a warning
  ["kg-img-tab-table", tabs("opening line\n\n| a | b |\n| - | - |\n| 1 | 2 |\n\n" + IMG + "\n"), { offsets: IMG }],
  ["kg-img-tab-rule", tabs("opening line\n\n***\n\n" + IMG + "\n"), { offsets: IMG }],
  // Known gaps: img right under a footnote definition, one token and heading
  ["kg-img-under-token-fn", FN + "[^1]: first\n" + IMG + "\n\nafter words\n", { offsets: IMG }],
  ["kg-img-under-token-fn-page", FN + "second words here\n\n[^1]: first\n" + IMG + "\n\nafter words\n", img("words here")],
  ["kg-img-under-heading-fn", FN + "[^1]: ## Title\n" + IMG + "\n\nafter words\n", { offsets: IMG }],
  // Sample of the documented limits
  ["doc-start-under-math-top", "$$\nx = 1\n$$\nplain words\n", { word: "plain" }],
  ["doc-start-under-percent-moved", "% c\nplain words\n", { offsets: "plain" }],
  ["doc-start-after-raw-blank", "<div>raw</div>\n\nplain words\n", { word: "plain" }],
  ["doc-start-after-raw-blank-second", "<div>raw</div>\n\nplain words\n", { word: "words" }],
  ["doc-start-after-raw-blank-quote", "> <div>raw</div>\n>\n> plain words\n", { word: "plain" }],
  ["doc-start-note-after-table", ":::{note}\n| a | b |\n| - | - |\n| 1 | 2 |\n\nplain words\n:::\n", { word: "plain" }],
  ["doc-start-note-after-table-second", ":::{note}\n| a | b |\n| - | - |\n| 1 | 2 |\n\nplain words\n:::\n", { word: "words" }],
  ["doc-start-quote-after-fence", "> ```\n> code\n> ```\n>\n> plain words\n", { word: "plain" }],
  ["doc-start-after-fn-blank", FN + "[^1]: note\n\nplain words\n", { word: "plain" }],
  ["doc-version-note", ":::{versionadded} 1.0\nplain words\n:::\n", { word: "words" }],
  ["doc-tab-footnote", FN + tabs("plain words\n\n[^1]: The note.\n"), { word: "words" }],
  ["doc-raw-in-item-ends-after", "- <div>alpha\n  </div>\n\n  tail words\n", { from: "alpha", to: "tail" }],
  ["doc-img-closing-note-after-target-blank-quote", "> (tgt)=\n>\n> " + IMG + "\n> more words\n", { offsets: IMG }],
];
