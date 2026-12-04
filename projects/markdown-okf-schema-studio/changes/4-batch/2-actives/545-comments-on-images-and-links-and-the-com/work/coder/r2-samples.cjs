// The PR body's samples, selected and posted by the page. From the worktree, after `just compile`:
//   node --import ./scripts/register-myst-patches.mjs <this file>
const run = require("./r2-harness.cjs");
const L = (...lines) => lines.join("\n") + "\n";
const URL = "https://example.com/notes";
run([
  ["cell-words-and-image", L("| Report | Graph |", "| --- | --- |", "| Weekly | see ![load graph](load.png) |"), "see", "img#0|after"],
  ["cell-url", L("| Report | Link |", "| --- | --- |", "| Weekly | see " + URL + " |"), "see", URL],
  ["paragraph-url", L("Read the notes at " + URL + " first."), "the notes", URL],
  ["paragraph-image", L("Read the graph ![load graph](load.png) first."), "the graph", "img#0|after"],
  ["image-alone", L("| Report | Graph |", "| --- | --- |", "| Weekly | ![load graph](load.png) |"), "img#0|before", "img#0|after"],
]);
