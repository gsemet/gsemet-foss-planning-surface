// Round 6, after the cut: an end inside an image or a URL in a backtick-fenced note, by the worktree
// and by f2fb635. Run from the worktree root.
"use strict";
const lib = require("./r6-lib.cjs");

(async () => {
  for (const line of ["see ![alt text](a.png) now", "see https://example.com/x now"]) {
    const source = `Intro.\n\n\`\`\`{note}\n${line}\n\`\`\`\n`;
    const inside = source.indexOf(/text|example/u.exec(line)[0]) + 2;
    for (const [start, end] of [[source.indexOf("see"), inside], [inside, source.indexOf("now") + 3]]) {
      for (const k of ["base", "head"]) {
        const t = lib.tree(k);
        const result = await t.place.planNewThread(source, { kind: "offsets", start, end }, lib.THREAD);
        const written = t.edit.applyTextEdits(source, result.edits);
        console.log(k, JSON.stringify(written.slice(0, written.indexOf("<!-- COMMENT:t_1:thread"))));
      }
    }
  }
})();
