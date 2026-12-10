// The body of an expanded HTML-comment chip selected in the preview, in a tight item, a paragraph
// and a loose item.
const open = ".okf-chip";
module.exports = [
  ["item-chip-word", "- alpha\n  <!-- bravo -->\n  charlie\n- delta\n", { word: "bravo", click: open }],
  ["item-chip-to-after", "- alpha\n  <!-- bravo -->\n  charlie\n- delta\n", { from: "bravo", to: "charlie", click: open }],
  ["para-chip-word", "alpha\n<!-- bravo -->\ncharlie\n", { word: "bravo", click: open }],
  ["loose-chip-word", "- alpha\n  <!-- bravo -->\n  charlie\n\n- delta\n", { word: "bravo", click: open }],
  ["oneline-chip-word", "- alpha <!-- bravo --> charlie\n- delta\n", { word: "bravo", click: open }],
];
