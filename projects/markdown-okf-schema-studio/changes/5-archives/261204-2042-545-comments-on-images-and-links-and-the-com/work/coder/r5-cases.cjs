// Round 5: the inspector's forms of round 4. Each: [name, source, [[startWord, endWord], ...]].
"use strict";
const NL = "\n";
const L = (...l) => l.join(NL) + NL;
const dl = (...b) => L("Term", ": First text.", "", ...b.map((x) => (x ? "    " + x : "")), "", "After.");
const fn = (...b) => L("x[^1]", "", "[^1]: First note.", "", ...b.map((x) => (x ? "    " + x : "")), "", "After.");

module.exports = [
  ["1-fn-nested-alert", fn("> Someone wrote:", "> > [!NOTE]", "> > Check the load."), [["Check", "Check"], ["load.", "load."], ["Someone", "wrote:"]]],
  ["2a-dl-term", dl("> > : alpha"), [["Term", "Term"], ["First", "First"], ["alpha", "alpha"]]],
  ["2b-ordered", "1.  item one\n\n    > > : alpha\n", [["alpha", "alpha"], ["item", "one"], ["one", "one"]]],
  ["3a-dl-math", dl("alpha plain words", "$$", "x = 1", "$$"), [["words", "words"], ["plain", "words"], ["alpha", "alpha"]]],
  ["3b-dl-setext", dl("alpha plain words", "---"), [["words", "words"], ["plain", "words"]]],
  ["4a-fn-math", fn("alpha plain words", "$$", "x = 1", "$$"), [["words", "words"], ["plain", "words"], ["alpha", "alpha"], ["plain", "plain"]]],
  ["4c-fn-math-first", "x[^1]\n\n[^1]: alpha plain words\n    $$\n    x = 1\n    $$\n", [["words", "words"]]],
  ["m1-fn-plus", fn("> - +++"), [["note.", "+++"], ["+++", "+++"], ["First", "note."]]],
  ["m2-fn-head-item", fn("- ## alpha"), [["alpha", "alpha"]]],
  ["m2-fn-head-item-words", fn("- ## alpha bravo", "  charlie delta"), [["alpha", "alpha"], ["bravo", "bravo"], ["charlie", "charlie"]]],
  ["m2-dl-head-item", dl("- ## alpha bravo"), [["alpha", "alpha"], ["bravo", "bravo"]]],
];
