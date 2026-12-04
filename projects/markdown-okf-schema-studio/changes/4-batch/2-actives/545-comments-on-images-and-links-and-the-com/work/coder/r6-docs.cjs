// Round 6: removes from the user doc, REVIEW-226, the skill and the CHANGELOG the claims of what the cut
// removed, and names the limits that remain. Run from the worktree root.
"use strict";
const fs = require("node:fs");
function edit(file, fn) {
  let lines = fs.readFileSync(file, "utf8").split("\n");
  lines = fn(lines);
  fs.writeFileSync(file, lines.join("\n"));
}
const find = (lines, start) => {
  const at = lines.findIndex((line) => line.startsWith(start));
  if (at < 0) throw new Error(`missing ${start}`);
  return at;
};
const cut = (lines, from, to, add = []) => {
  const a = find(lines, from);
  const b = to === undefined ? a + 1 : find(lines, to);
  lines.splice(a, b - a, ...add);
};

edit("docs/user/review-comments.md", (l) => {
  cut(l, "- A passage that starts or ends on an image, a URL or an `<img>` tag in a later", "- A passage that starts or ends in words under a tag line", [
    "- A passage that starts or ends in a later paragraph or heading of a footnote or definition list",
    "  indented four spaces or more, such as `    Second plain words here` after `[^1]: First.` or",
    "  `: First.` and a blank line. In a footnote, a comment inside such a paragraph shows a badge; a",
    "  definition list is highlighted whole.",
    "- A passage that starts or ends in words of a footnote definition (`[^1]: The first note.`).",
    "- A passage in a list item written over two lines in a tight list, at top level or in a quote.",
    "- A passage in a table written without outer pipes, or in a table inside a quote or an alert.",
    "- A passage in a paragraph that display math (`$$`) follows with no blank line, such as at top",
    "  level, in a quote, a note, a warning or a dropdown, in a definition list or a list item's second",
    "  paragraph.",
    "- A passage in an indented heading after a list item (`    ## Head title` under `1. item`).",
  ]);
  cut(l, "- A passage that ends on a literal backslash the preview shows", "- A passage that starts or ends in a `list-table` written inside", [
    "- A passage that ends on a literal backslash the preview shows at the end of a line, and any",
    "  passage in a `list-table` with a row that ends in one (`  - y\`).",
  ]);
  cut(l, "- A passage that starts at the first character of a footnote definition also", "- After a line that ends in a literal backslash");
  cut(l, "  the first character of the next list item or `list-table` row or cell", "- A web address that touches", [
    "  the first character of the next list item also highlights that backslash: `- one\` followed by",
    "  `- two words`.",
  ]);
  cut(l, "- In a note or a list table fenced with backticks", "- In a table written in HTML", [
    "- In a note or a list table fenced with backticks (`` ```{note} ``, `` ```{list-table} ``), the",
    "  markers stay around the words: a viewer that does not know MyST shows these as code, markers",
    "  included. There, an end inside an image or a URL, or beside an image that is a paragraph of its",
    "  own, widens to the whole block.",
  ]);
  return l;
});

edit("requirements/tiers/swrs/review-annotations/SwRS-MDOKFSTUDIO-REVIEW-226.md", (l) => {
  l[find(l, "| Words of a cell of a pipe table")] = l[find(l, "| Words of a cell of a pipe table")].replace("(outer pipes or none, in a quote or a `table` directive too)", "(in a `table` directive too)");
  cut(l, "| Words of a footnote definition, or of a line after", "| A passage that starts at the first character of a list item, a table row", [
    "| Words of a line after the first of a list item in a loose list | The markers surround those words |",
  ]);
  l[find(l, "| Such a passage after a line that ends in a literal backslash")] = "| Such a passage after a list item that ends in a literal backslash, which the page shows (`- one\` then `- two words`) | The start marker is before that backslash, and the highlight also takes it (known limit) |";
  cut(l, "| A passage that starts at the first character of a footnote definition |");
  const row = find(l, "| An end on an image, a URL or an `<img>` tag in a later paragraph");
  l.splice(row, 1,
    "| An end in a later paragraph or heading of a footnote or definition list indented four spaces or more, such as `    Second plain words here` after `[^1]: First.` or `: First.` and a blank line | Block markers surround the whole top-level block (known limit): in a footnote a passage inside it shows a badge, a definition list is highlighted whole |",
    "| An end in words of a footnote definition, in a tight list item written over two lines at top level or in a quote, in a table without outer pipes, in a table inside a quote or an alert, in a paragraph that display math follows with no blank line (not in the first paragraph of a top-level list item), or in an indented heading after a list item | Block markers surround the whole top-level block (known limit) |");
  const tag = find(l, "| An end on an `<img>` tag that makes an HTML block of its own");
  l[tag] = l[tag].replace("Not so in a later indented paragraph,", "Not so in a later indented paragraph,");
  l[find(l, "| An end on a literal backslash the page shows")] = "| An end on a literal backslash the page shows at the end of a line, and any end in a `list-table` with a row that ends in one (`  - y\`) | Block markers surround the whole top-level block (known limit) |";
  const s4 = find(l, "- AND words inside a directive fenced with backticks");
  l.splice(s4 + 1, 0, "- AND in such a directive an end inside an image or a URL, or beside an image that is a paragraph of its own, takes no inline marker: it widens to the whole top-level block (known limit)");
  const v = find(l, "- Method: test/core/comments/inFilePlacement.test.ts");
  l[v] = l[v]
    .replace(" in a wrapped tight item, a table without outer pipes, a quoted table, a footnote definition, a later indented paragraph and heading of a footnote and of a definition list,", "")
    .replace(", a `list-table` with a row that ends in a literal backslash", "");
  return l;
});

edit("skills/writing-for-markdown-okf-schema-studio/references/examples.md", (l) => {
  cut(l, "- an image, a URL or an `<img>` tag that a passage starts or ends on in a later paragraph of a", "  footnote or definition list indented four spaces or more", [
    "- a passage that starts or ends in a later paragraph or heading of a",
  ]);
  return l;
});

edit("CHANGELOG.md", (l) => {
  console.log(JSON.stringify(l.slice(8, 13)));
  return l;
});
