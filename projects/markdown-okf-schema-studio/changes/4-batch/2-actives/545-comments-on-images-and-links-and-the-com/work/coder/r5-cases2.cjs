// Round 5: heading in a list item, and what follows it.
"use strict";
const L = (...l) => l.join("\n") + "\n";
const dl = (...b) => L("Term", ": First text.", "", ...b.map((x) => (x ? "    " + x : "")), "", "After.");
const fn = (...b) => L("x[^1]", "", "[^1]: First note.", "", ...b.map((x) => (x ? "    " + x : "")), "", "After.");
module.exports = [
  ["fn-under", fn("- ## alpha bravo", "  charlie delta"), [["charlie", "charlie"], ["delta", "delta"], ["bravo", "charlie"]]],
  ["fn-under-nolist", fn("- ## alpha bravo", "charlie delta"), [["charlie", "charlie"], ["delta", "delta"]]],
  ["fn-under-blank", fn("- ## alpha bravo", "", "charlie delta"), [["charlie", "charlie"], ["delta", "delta"]]],
  ["fn-under-para", fn("- ## alpha", "plain words here"), [["plain", "words"], ["words", "words"]]],
  ["dl-under", dl("- ## alpha bravo", "  charlie delta"), [["charlie", "charlie"], ["delta", "delta"]]],
  ["top-under", L("- ## alpha bravo", "  charlie delta"), [["charlie", "charlie"], ["delta", "delta"]]],
  ["fn-setext", fn("alpha plain words", "---"), [["words", "words"], ["plain", "words"]]],
  ["fn-math1", fn("alpha plain words", "$$x = 1$$"), [["words", "words"]]],
  ["fn-math-quote", fn("> alpha plain words", "> $$", "> x = 1", "> $$"), [["words", "words"]]],
  ["fn-math-list", fn("- alpha plain words", "  $$", "  x = 1", "  $$"), [["words", "words"]]],
  ["fn-math-label", fn("alpha plain words", "$$", "x = 1", "$$ (eq1)", "more words"), [["words", "words"], ["more", "more"]]],
  ["fn-math-two", fn("alpha plain", "bravo words", "$$", "x = 1", "$$"), [["words", "words"], ["alpha", "alpha"], ["plain", "bravo"]]],
  ["dl-math-two", dl("alpha plain", "bravo words", "$$", "x = 1", "$$"), [["words", "words"], ["alpha", "alpha"], ["plain", "bravo"]]],
];
