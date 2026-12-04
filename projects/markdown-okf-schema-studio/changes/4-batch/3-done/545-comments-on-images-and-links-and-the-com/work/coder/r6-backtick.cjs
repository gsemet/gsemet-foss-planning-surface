// Round 6, after the cut: in backtick-fenced directives only, which image or address selections show a
// marker to a plain CommonMark reader in the worktree and not at f2fb635. Not the sweep: a few forms.
// Run from the worktree root: node --import ./scripts/register-myst-patches.mjs <this file>.
"use strict";
const path = require("node:path");
const lib = require("./r6-lib.cjs");
const MarkdownIt = require(path.join(lib.WT, "node_modules/markdown-it"));

const reader = new (MarkdownIt.default ?? MarkdownIt)({ html: true });
const visible = (written) => /COMMENT:t_1:(?:start|end) --&gt;/u.test(reader.render(written.split("{S}").join(lib.SM).split("{E}").join(lib.EM)));

const FORMS = [
  "see ![alt text](a.png) now",
  "see ![alt\ntext](a.png) now",
  "see [![i](a.png)](b.md) now",
  "see https://example.com/long/path now",
  "see <https://example.com/x> now",
  "see ab_https://example.com/x now",
  "see <img src=\"a.png\"> now",
  "![alt text](a.png) now",
  "https://example.com/x now",
  "<img src=\"a.png\">",
  "<img src=\"a.png\"\nalt=\"alt\">",
  "- see ![alt](a.png)\n- <img src=\"a.png\">",
  "![alt](a.png)",
  "- ![alt](a.png)\n- more",
  "| a | b |\n|---|---|\n| x | ![alt](a.png) |",
  "> <img src=\"a.png\">",
  "https://example.com/x",
];
const sources = FORMS.map((form) => `Intro.\n\n\`\`\`{note}\nFirst words here.\n\n${form}\n\`\`\`\n\nAfter.\n`);
sources.push("Intro.\n\n```{list-table}\n* - words here\n  - B\n* - D\n  - <img src=\"a.png\">\n```\n\nAfter.\n");
sources.push("Intro.\n\n```{list-table}\n* - words here\n  - see https://example.com/x\n* - ![alt](a.png)\n  - z\n```\n\nAfter.\n");

/** Source offsets where a selection may start or end: token edges and the middle of addresses. */
function cuts(source) {
  const from = source.indexOf("```{");
  const to = source.lastIndexOf("```");
  const found = new Set();
  for (const m of source.slice(0, to).matchAll(/<img[^>]*>|!\[|\]\([^)]*\)|[\p{L}\p{N}]+/gu)) {
    if (m.index <= source.indexOf("\n", from)) continue;
    found.add(m.index);
    found.add(m.index + m[0].length);
  }
  return [...found].sort((a, b) => a - b);
}

async function plan(k, source, start, end) {
  const t = lib.tree(k);
  const result = await t.place.planNewThread(source, { kind: "offsets", start, end }, lib.THREAD);
  if ("refused" in result) return "REFUSED";
  return t.edit.applyTextEdits(source, result.edits).replace(/<!-- COMMENT:t_1:thread[\s\S]*?-->/u, "[T]")
    .split(lib.SM).join("{S}").split(lib.EM).join("{E}");
}

(async () => {
  let total = 0;
  let lost = 0;
  for (const source of sources) {
    const list = cuts(source);
    const more = [];
    const wider = [];
    for (const start of list) {
      for (const end of list) {
        if (end <= start) continue;
        const head = await plan("head", source, start, end);
        const base = await plan("base", source, start, end);
        if (visible(head) && !visible(base)) more.push({ selected: source.slice(start, end), head, base });
        if (!visible(head) && visible(base)) wider.push({ selected: source.slice(start, end), head, base });
      }
    }
    total += more.length;
    lost += wider.length;
    if (more.length) console.log("SHOWN MORE", JSON.stringify(source), more.length, JSON.stringify(more.slice(0, 1)));
    if (wider.length) console.log("SHOWN LESS", JSON.stringify(source), wider.length, JSON.stringify(wider.slice(0, 2)));
  }
  console.log("TOTAL shown more", total, "shown less", lost);
})();
