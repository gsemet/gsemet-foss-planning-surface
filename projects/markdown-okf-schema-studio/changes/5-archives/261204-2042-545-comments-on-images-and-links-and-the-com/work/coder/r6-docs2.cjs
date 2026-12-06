// Round 6: the CHANGELOG and requirements log edits. Keeps each file's line endings.
"use strict";
const fs = require("node:fs");
function edit(file, a, b) {
  const raw = fs.readFileSync(file, "utf8");
  const crlf = raw.includes("\r\n");
  const s = raw.split("\r\n").join("\n");
  if (!s.includes(a)) throw new Error(`missing ${a}`);
  const out = s.replace(a, () => b);
  fs.writeFileSync(file, crlf ? out.split("\n").join("\r\n") : out);
  console.log(file, crlf ? "crlf" : "lf");
}
edit("CHANGELOG.md",
  "  so do one on an `<img>` tag alone on its line and one on words of an indented later paragraph of a footnote or\n  definition list (CR-545",
  "  so does one on an `<img>` tag alone on its line (CR-545");
edit("requirements/tiers/log.md", "## 2026-12-04\n",
  "## 2026-12-04\n\n### CR-545 cut short\n\n- SwRS-MDOKFSTUDIO-REVIEW-226: removed the later-paragraph, table, footnote, tight-item and\n  list-table backslash readings (back to the behaviour of main, now known limits); kept the image and\n  URL rules; added the backtick-fenced directive narrowing around images and URLs.\n");
