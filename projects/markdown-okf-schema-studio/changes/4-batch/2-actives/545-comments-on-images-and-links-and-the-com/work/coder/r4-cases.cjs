// The sources of round 4: [name, source, words to select].
const B = "\\";
module.exports = [
  ["f2", "Intro.\n\n> > deeper words\n> [^1]: like this.\n\nAfter.\n", ["deeper", "like", "words"]],
  ["lazy-top", "Intro.\n\n> deeper words\n[^1]: like this.\n\nAfter.\n", ["deeper", "like"]],
  ["lazy-list", "Intro.\n\n- - deeper words\n  [^1]: like this.\n\nAfter.\n", ["deeper", "like"]],
  ["quote-fn", "Intro.\n\n> quoted words\n> [^1]: like this.\n\nAfter.\n", ["quoted", "like"]],
  ["quote-fn-real", "x[^1]\n\n> [^1]: quoted note words\n\nAfter.\n", ["note"]],
  ["list-fn-real", "x[^1]\n\n- [^1]: listed note words\n\nAfter.\n", ["note"]],
  ["fn-table", "x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n", ["plain", "H", "y"]],
  ["fn-table-near", "x[^1]\n\nMiddle.\n\n[^1]: First note.\n\n  | H | I |\n  | - | - |\n  | y | cell plain words |\n", ["plain"]],
  ["dl-table", "Term\n: First.\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n", ["plain", "H"]],
  ["list-table-pipe", "- item\n\n    | H | I |\n    | - | - |\n    | y | cell plain words |\n", ["plain", "H"]],
  ["bs-div", `Intro.\n\nends with plain words${B}\n<div>raw</div>\n\nAfter.\n`, ["plain", "words", "ends"]],
  ["bs-div-note", `:::{note}\nends with plain words${B}\n<div>raw</div>\n:::\n`, ["plain", "words"]],
  ["no-bs-div", "Intro.\n\nends with plain words\n<div>raw</div>\n\nAfter.\n", ["plain", "words"]],
];
