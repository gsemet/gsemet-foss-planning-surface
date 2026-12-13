const tab = (b) => "::::{tab-set}\n:::{tab-item} A\n" + b + ":::\n:::{tab-item} B\nother tab\n:::\n::::\n\nAfter.\n";
module.exports = [
  ["tab-math-blank", tab("plain words\n\n$$\nx = 1\n$$\n"), { word: "words" }],
  ["tab-math-before", tab("$$\nx = 1\n$$\n\nplain words\n"), { word: "words" }],
  ["tab-math-tight", tab("plain words\n$$\nx = 1\n$$\n"), { word: "words" }],
];
