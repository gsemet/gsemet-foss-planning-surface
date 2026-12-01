// Searches test/ and tests/ for the cases the Known gaps bullet says no automated test holds:
// U+2003, U+3000, U+FEFF, U+202F or U+0000 (literal or written as an escape) shortly before "@start",
// with U+00A0 as the contrast that proves the search finds an existing case.
// Usage (from the worktree): node gaps.cjs
const { execFileSync } = require("node:child_process");
const fs = require("node:fs");
const files = execFileSync("git", ["ls-files", "-z", "--", "test", "tests"], { encoding: "utf8" })
  .split("\0")
  .filter((f) => /\.(ts|tsx|js|cjs|mjs|json|md|puml|py|html)$/u.test(f));
const searches = {
  "U+2003/U+3000/U+FEFF/U+202F/U+0000 before @start":
    /(?:[ 　﻿ \u0000]|\\u\{?(?:2003|3000|feff|202f|0000)\}?|\\x00|\\0(?![0-9])|&#(?:8195|12288|65279|8239|x2003|x3000|xfeff|x202f);)[^\r\n]{0,60}?@start/giu,
  "contrast: U+00A0 before @start": /(?: |\\u\{?00a0\}?|\\xa0)[^\r\n]{0,60}?@start/giu,
};
console.log("files searched:", files.length);
for (const [name, re] of Object.entries(searches)) {
  const hits = [];
  for (const f of files) {
    fs.readFileSync(f, "utf8")
      .split("\n")
      .forEach((line, i) => {
        re.lastIndex = 0;
        if (re.test(line)) hits.push(`${f}:${i + 1}`);
      });
  }
  console.log(`${name}: ${hits.length} matching lines ${hits.join(" ")}`);
}
