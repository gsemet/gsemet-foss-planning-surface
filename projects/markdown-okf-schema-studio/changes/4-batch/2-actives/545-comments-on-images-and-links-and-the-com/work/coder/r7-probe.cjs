// Round 7: targeted forms around the three items, base (f2fb635) against the worktree: comment
// placement, what a plain reader shows and Copy as Markdown. Run from the worktree root with
// node --import ./scripts/register-myst-patches.mjs <script>.
"use strict";
const L = require("./r6-lib.cjs");
const path = require("node:path");
const MarkdownIt = require(path.join(L.WT, "node_modules/markdown-it"));

const I = "";
const md = new (MarkdownIt.default ?? MarkdownIt)({ html: true });

/** The markers a plain reader shows as text. */
const visible = (written) => {
  if (/^(REFUSED|ERROR|NOFRAME)/u.test(written)) return "-";
  const full = written.split("{S}").join(L.SM).split("{E}").join(L.EM).replace("[T]", "");
  const found = md.render(full).match(/&lt;!-- COMMENT:t_1:(start|end)/gu) ?? [];
  return found.map((text) => text.split(":").pop()).join("+") || "none";
};

const edge = (line, endLine, text, offset) => ({ frames: [{ line, endLine }], text, offset });

const note = (body, name = "note") => `Intro.\n\n\`\`\`{${name}}\n${body}\n\`\`\`\n`;
const cases = [];
/** A selection of `from`..`to` (offsets of `text`) in the lines `line..endLine`. */
const add = (tag, source, line, endLine, text, from, to) => cases.push([tag, source, { start: edge(line, endLine, text, from), end: edge(line, endLine, text, to) }]);
const both = (tag, written, shown, tail = "") => {
  const text = `See ${shown} now words`;
  const body = `See ${written} now words`;
  const lines = body.split("\n").length;
  const source = note(body) + tail;
  add(`1 ${tag}: words after`, source, 4, 3 + lines, text, text.indexOf("now"), text.length);
  add(`1 ${tag}: See..through`, source, 4, 3 + lines, text, 0, 4 + shown.length);
};
both("img", "<img src=\"a.png\">", I);
both("nested", "![a [b] c](x.png)", I);
both("parens", "![a](x_(1).png)", I);
both("label", "![label]", I, "\n[label]: a.png\n");
both("wrapped", "![a\nb](x.png)", I);
both("after link", "[docs](b.md) ![x](y.png)", `docs ${I}`);
both("plain image", "![x](a.png)", I);
for (const [tag, written] of [["img", "<img src=\"a.png\">"], ["nested", "![a [b] c](x.png)"], ["label", "![label]"], ["plain image", "![x](a.png)"]]) {
  const tail = written === "![label]" ? "\n[label]: a.png\n" : "";
  const table = note(`* - words here\n  - B\n* - D\n  - ${written}`, "list-table") + tail;
  add(`1 list-table ${tag}: image alone`, table, 7, 7, I, 0, 1);
  add(`1 note ${tag}: image alone`, note(`before words\n\n${written}`) + tail, 6, 6, I, 0, 1);
}

const URL = "https://e.org/path/page";
const para = (source, text, part, line = 1) => {
  const from = text.indexOf(part);
  add(`2 ${JSON.stringify(source)} select ${part}`, source, line, line, text, from, from + part.length);
};
para(`[${URL} docs](b.md)\n`, `${URL} docs`, "https://e.org");
para(`See [${URL} docs](b.md) now.\n`, `See ${URL} docs now.`, "https://e.org");
para(`See [${URL} docs][ref] now.\n\n[ref]: b.md\n`, `See ${URL} docs now.`, "https://e.org");
para(`See [go ${URL}](b.md) now.\n`, `See go ${URL} now.`, "e.org/path");
para(`[${URL} docs](b.md) and ${URL} bare.\n`, `${URL} docs and ${URL} bare.`, "https://e.org");
para(`See ${URL} now.\n`, `See ${URL} now.`, "https://e.org");

const two = (tag, source, line, endLine, text, from, to) => add(`3 ${tag}`, source, line, endLine, text, from, to);
const T = `one words\n${I}`;
two("note: words through image on next line", note("one words\n![x](a.png)"), 4, 5, T, 0, T.length);
two("note: words from 'words' through image", note("one words\n![x](a.png)"), 4, 5, T, 4, T.length);
two("note: image on next line alone", note("one words\n![x](a.png)"), 4, 5, T, T.length - 1, T.length);
two("note: words through img tag on next line", note("one words\n<img src=\"a.png\">"), 4, 5, T, 0, T.length);
two("note: image then words", note("![x](a.png)\none words"), 4, 5, `${I}\none words`, 0, 1);
two("note: image own paragraph", note("one words\n\n![x](a.png)"), 6, 6, I, 0, 1);
two("note list: item words through image", note("- one words\n  ![x](a.png)"), 4, 5, T, 0, T.length);
two("top: words through image", "one words\n![x](a.png)\n", 1, 2, T, 0, T.length);
two("note quote: words through image", note("> one words\n> ![x](a.png)"), 4, 5, T, 0, T.length);
two("note quote: from 'words' through image", note("> one words\n> ![x](a.png)"), 4, 5, T, 4, T.length);
two("note CRLF: from 'words' through image", note("one words\n![x](a.png)").replace(/\n/gu, "\r\n"), 4, 5, T, 4, T.length);
two("note: two images", note("![y](b.png)\n![x](a.png)"), 4, 5, `${I}\n${I}`, 0, 3);
two("note: link line then image", note("[docs](b.md)\n![x](a.png)"), 4, 5, `docs\n${I}`, 0, 6);
two("note: image after option line", note(":class: tip\n![x](a.png)"), 5, 5, I, 0, 1);
two("note: image under a list", note("- one\n\n![x](a.png)"), 6, 6, I, 0, 1);
two("note: list item that is an image", note("- one\n- ![x](a.png)"), 5, 5, I, 0, 1);
two("list-table: words then image in a cell", note("* - one words\n    ![x](a.png)\n  - B", "list-table"), 4, 5, T, 4, T.length);
two("colon note: words through img tag", "Intro.\n\n:::{note}\nSee <img src=\"a.png\"> now words\n:::\n", 4, 4, `See ${I} now words`, 0, 5);
const split = (tag, written) => {
  const source = note(`first words\n\nSee ${written} now`) + (written === "![label]" ? "\n[label]: a.png\n" : "");
  cases.push([`1 split ${tag}: first paragraph through image`, source, { start: edge(4, 4, "first words", 0), end: edge(6, 6, `See ${I} now`, 5) }]);
  cases.push([`1 split ${tag}: from image to the end`, source, { start: edge(6, 6, `See ${I} now`, 4), end: edge(6, 6, `See ${I} now`, 9) }]);
};
split("img", "<img src=\"a.png\">");
split("label", "![label]");

(async () => {
  const only = process.argv[2] ? new RegExp(process.argv[2], "u") : undefined;
  for (const [tag, source, selection] of cases) {
    if (only && !only.test(tag)) continue;
    const out = {};
    for (const k of ["base", "head"]) {
      const written = await L.comment(k, source, selection);
      const shown = /^(REFUSED|ERROR|NOFRAME)/u.test(written) ? { text: "-" } : await L.shows(written);
      let copy;
      try {
        const frames = await L.tree(k).frames.renderPage(source);
        copy = frames ? undefined : undefined;
        copy = JSON.stringify([false, true].map((balanceEdges) => L.tree(k).copy.rawMarkdownForSelection(source, selection.start, selection.end, { balanceEdges }) ?? null));
      } catch (error) {
        copy = `ERROR ${error.message}`;
      }
      out[k] = { written: written.replace(/\n*\[T\]\n?/u, ""), shows: shown.text, plain: visible(written), copy };
    }
    const same = out.base.written === out.head.written;
    console.log(`\n### ${tag} | placement ${same ? "SAME" : "DIFFERS"} | copy ${out.base.copy === out.head.copy ? "SAME" : "DIFFERS"}`);
    for (const k of same && out.base.copy === out.head.copy ? ["head"] : ["base", "head"]) {
      console.log(k, JSON.stringify(out[k].written), "| plain shows", out[k].plain, "| highlights", JSON.stringify(out[k].shows), "| copy", out[k].copy);
    }
  }
})();
