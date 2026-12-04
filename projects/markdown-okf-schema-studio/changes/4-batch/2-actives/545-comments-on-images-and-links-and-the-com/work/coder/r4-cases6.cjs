// Round 4, sixth set: a literal backslash directly before another block that ends the paragraph.
const B = process.env.NOBS ? "" : "\\";
const before = (block) => `Intro.\n\nplain words${B}\n${block}\n\nAfter.\n`;
module.exports = [
  ["heading", before("# Head"), ["words"]],
  ["star-rule", before("***"), ["words"]],
  ["under-rule", before("___"), ["words"]],
  ["math", before("$$\na\n$$"), ["words"]],
  ["table", before("| H |\n| - |"), ["words"]],
  ["bare-table", before("H | I\n--- | ---"), ["words"]],
  ["target", before("(tgt)=\n# Head"), ["words"]],
  ["comment-line", before("% note"), ["words"]],
  ["footnote-def", before("[^1]: n"), ["words"]],
  ["quote", before("> q"), ["words"]],
  ["list-one", before("1. a"), ["words"]],
  ["fence", before("```\nc\n```"), ["words"]],
  ["html", before("<div>raw</div>"), ["words"]],
];
