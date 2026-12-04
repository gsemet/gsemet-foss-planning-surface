// Round 6, after the cut: as r6-lone.cjs, but what the page highlights. Every selection (offsets at word and construct edges) of sources with a line
// that is only an image, placed by the worktree and by f2fb635. Counts where a plain reader shows more
// markers than main ("more"), and prints one of each. Run from the worktree root.
"use strict";
const lib = require("./r6-lib.cjs");
const MarkdownIt = require(`${lib.WT}/node_modules/markdown-it`);

const IMAGES = ["![alt](a.png)", "<img src=\"a.png\">", "![one](a.png) ![two](b.png)", "[![alt](a.png)](b.md)",
  "![alt](a.png) <br>", "**![alt](a.png)**"];
const AROUND = [["", "\n\nafter words"], ["before words\n\n", ""], ["before words\n", ""], ["", "\nafter words"],
  ["before words\n\n", "\n\nafter words"], ["- ", "\n- after words"], ["- before words\n- ", ""], ["> ", "\n\nafter words"],
  ["before words\n\n> ", ""], ["- lead\n\n  ", "\n\nafter words"], ["## Head\n", "\n\nafter words"], ["before words\n\n", "\n## Head words"],
  ["| a | b |\n|---|---|\n| ", " | z |"], ["Term\n: ", "\n\nafter words"], [":::{note}\n", "\n:::\n\nafter words"]];
const WRAPS = [["```{note}\n", "\n```"], ["````{dropdown} T\n", "\n````"], [":::{note}\n", "\n:::"], ["", ""]];

const shown = (written) => {
  const full = written.split("{S}").join(lib.SM).split("{E}").join(lib.EM).replace("[T]", "");
  return (new MarkdownIt({ html: true }).render(full).match(/&lt;!-- COMMENT:/gu) ?? []).length;
};

async function place(k, source, start, end) {
  const t = lib.tree(k);
  const result = await t.place.planNewThread(source, { kind: "offsets", start, end }, lib.THREAD);
  if ("refused" in result) return "REFUSED";
  return t.edit.applyTextEdits(source, result.edits).replace(/<!-- COMMENT:t_1:thread[\s\S]*?-->/u, "[T]")
    .split(lib.SM).join("{S}").split(lib.EM).join("{E}");
}

(async () => {
  let total = 0;
  let more = 0;
  let other = 0;
  const seen = new Map();
  for (const [open, close] of WRAPS) {
    for (const [before, after] of AROUND) {
      for (const image of IMAGES) {
        const source = `Intro.\n\n${open}${before}${image}${after}${close}\n`;
        const at = source.indexOf(image);
        const points = new Set([at, at + image.length]);
        for (const m of source.matchAll(/[A-Za-z]{3,}/gu)) {
          points.add(m.index);
          points.add(m.index + m[0].length);
        }
        const list = [...points].sort((a, b) => a - b);
        for (const start of list) {
          for (const end of list) {
            if (end <= start) continue;
            total += 1;
            const head = await place("head", source, start, end);
            const base = await place("base", source, start, end);
            if (head === base) continue;
            let kind;
            if (head === "REFUSED" || base === "REFUSED") kind = head === "REFUSED" ? "more refused" : "other";
            else {
              const h = await lib.shows(head);
              const b = await lib.shows(base);
              if (!h.text && b.text) kind = "more nothing";
              else if (h.text && b.text && !b.text.includes(h.text)) kind = "more highlight";
              else if (h.text && !b.text) kind = "other";
              else kind = "other";
            }
            if (kind.startsWith("more")) more += 1; else other += 1;
            const key = `${kind} ${open.slice(0, 4)} ${JSON.stringify(before)} ${JSON.stringify(after)}`;
            if (!seen.has(key)) seen.set(key, [source, source.slice(start, end), head, base]);
          }
        }
      }
    }
  }
  console.log("selections", total, "highlight worse than main", more, "other difference", other);
  for (const [key, [source, selected, head, base]] of seen) {
    if (!key.startsWith("more")) continue;
    console.log(key, JSON.stringify(selected), "\n   head", JSON.stringify(head.replace(/\n*\[T\]\n?$/u, "")),
      "\n   base", JSON.stringify(base.replace(/\n*\[T\]\n?$/u, "")));
  }
})();
