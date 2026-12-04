// Round 8: writes hand-placed end markers (the place the rule is about) as a results file for the
// Verifier's pixels.cjs, to see which neighbours of the image leave the marker last in its container.
// node r8-hand.cjs <out.json>
"use strict";
const H = '<img src="a.png" alt="alt">';
const list = [];
const add = (name, open, before, after, close) => {
  const body = (marked) => `Intro.\n\n${[open, ...before, marked ? H : H, ...(marked ? ["{E}"] : []), ...after, close].join("\n")}\n\nAfter.\n`;
  list.push({ name, source: body(false), written: body(true).replace("Intro.", "Intro.{S}") });
};
const w = ["words first", ""];
add("h-nothing", ":::{note}", w, [], ":::");
add("h-percent", ":::{note}", w, ["", "% a comment"], ":::");
add("h-definition", ":::{note}", w, ["", "[r]: b.md"], ":::");
add("h-html-comment", ":::{note}", w, ["", "<!-- hidden -->"], ":::");
add("h-target", ":::{note}", w, ["", "(tgt)="], ":::");
add("h-footnote-def", ":::{note}", w, ["", "[^n]: a note"], ":::");
add("h-percent-above", ":::{note}", ["words first", "", "% a comment"], [], ":::");
require("node:fs").writeFileSync(process.argv[2], JSON.stringify(list, null, 1));
