// "Copy as Markdown" on head and base, same sources, every selection from a word start to a later word end.
// node --import <head>/scripts/register-myst-patches.mjs copy.cjs <head root> <base root> [name filter]
// The two trees are loaded in one process from their own compiled out/ folders.
"use strict";
const path = require("node:path");
const [headRoot, baseRoot, filter] = process.argv.slice(2);
const load = (root) => ({
  frames: require(path.resolve(root, "out/test/core/mapping/rawCopyFrames")),
  copy: require(path.resolve(root, "out/src/core/mapping/rawCopy")),
});
const head = load(headRoot);
const base = load(baseRoot);

const B = "\\";
const SOURCES = {
  "bs-hardbreak": `alpha beta${B}\ngamma delta\n`,
  "bs-end-para": `alpha beta${B}\n\nnext words\n`,
  "bs-end-heading": `## alpha beta${B}\n\nnext words\n`,
  "bs-double": `alpha ${B}${B} beta ${B}${B}${B}${B}host${B}${B}share gamma\n`,
  "bs-win-path": `see C:${B}temp${B}new${B}file.txt now\n`,
  "bs-escapes": `not ${B}*bold${B}* and ${B}[link${B}] and ${B}_x${B}_ done\n`,
  "bs-code": `code \`a${B}b${B}\` then \`${B}n\` done\n`,
  "bs-quote-unc": `> Server:${B}\n> ${B}${B}${B}${B}host${B}${B}share now\n`,
  "bs-hard-then-bold": `first words${B}\n**${B}${B}n** and more\n`,
  "bs-hard-then-link": `first words${B}\n[${B}${B}n](u.md) and more\n`,
  "bs-list": `- one two${B}\n- three four\n`,
  "bs-list-hard": `- one two${B}\n  three four\n- five\n`,
  "bs-before-div": `ends with words${B}\n<div>raw text</div>\n\nafter it\n`,
  "bs-before-quote": `ends with words${B}\n> quoted text\n`,
  "bs-table": `| h one | h two |\n|---|---|\n| cell a${B} | cell b |\n| c ${B}| d | e f |\n`,
  "bs-listtable": `:::{list-table}\n* - x one\n  - y two${B}\n* - three four\n  - z five\n:::\n`,
  "bs-listtable-ticks": `\`\`\`{list-table}\n* - x one\n  - y two${B}\n* - three four\n  - z five\n\`\`\`\n`,
  "bs-note-hard": `:::{note}\nalpha beta${B}\ngamma ${B}d delta\n:::\n`,
  "bs-end-of-doc": `alpha beta${B}\n`,
  "bs-crlf": `alpha beta${B}\r\ngamma delta${B}\r\n\r\nnext words\r\n`,
  "bs-three": `a one${B}${B}${B}\nb two\n`,
  "bs-math": `value $a ${B}le b$ then words\n`,
  "img-alt": `see ![load graph](a.png) now then\n`,
  "img-bracket-alt": `see ![a [b] c](a.png) now then\n`,
  "img-wrapped": `see ![load\ngraph](a.png "ti\ntle") now then\n`,
  "img-linked": `see [![alt](a.png)](https://example.com) now then\n`,
  "img-ref": `see ![alt][pic] now ![pic] then\n\n[pic]: a.png\n`,
  "img-undefined-ref": `see ![citation needed] now ![x][nope] then\n`,
  "img-two": `one ![a](a.png) two ![b](b.png) three\n`,
  "img-cell": `| Step | Look |\n|---|---|\n| week ly | see ![alt](a.png) now |\n`,
  "img-list": `- first one\n- see ![alt](a.png) now\n- last one\n`,
  "img-heading": `## see ![alt](a.png) now\n\nbody text\n`,
  "img-html": `see <img src="a.png" alt="a > b"> now then\n`,
  "img-html-wrapped": `see <img src="a.png"\n  alt="x"> now then\n`,
  "img-html-own": `intro words\n\n> <img src="a.png">\n\nafter words\n`,
  "img-math-alt": `see ![$x$ and \`y\`](a.png) now\n`,
  "img-angle-dest": `see ![alt](<a b.png>) now then\n`,
  "img-paren-dest": `see ![alt](a.png?q=(1)) now then\n`,
  "img-backslash-alt": `see ![a${B}]b](a.png) now then\n`,
  "img-escaped-bang": `see ${B}![alt](a.png) now then\n`,
  "img-unclosed": `see ![alt](a.png now then\n`,
  "url-forms": `see <https://example.com/x> and https://example.com/y plus www.example.com or <ada@example.com> done\n`,
  "url-glued": `see ab_https://e.org/x and abhttps://e.org/y done\n`,
  "link-title": `see [the text](u.md "a\ntitle") now [ref one][r] then\n\n[r]: u.md "T"\n`,
  "fn-two": `intro[^1] words\n\n[^1]: first note here\n`,
  "fn-later": `intro[^1] words\n\n[^1]: first note.\n\n    second plain words\n\n    ## Head title\n`,
  "dl-later": `Term\n: first text.\n\n    second plain words\n`,
  "bare-table": `h one | h two\n--- | ---\ncell a | cell b\n`,
  "quoted-table": `> | h one | h two |\n> |---|---|\n> | cell a | cell b |\n`,
  "quoted-bare-table": `> h one | h two\n> --- | ---\n> cell a | cell b\n`,
  "tight-later": `- see this\n  more words\n- other one\n`,
  "deeper-quote": `Intro.\n\n> > deeper words\n> [^1]: like this.\n\nAfter.\n`,
  "deeper-quote-plain": `> > deeper words\n> lazy more words\n`,
  "deeper-quote-list": `> > deeper words\n> - item words\n`,
  "deeper-quote-ref": `> > deeper words\n> [r]: like this\n`,
  "quote-fn": `> quoted words\n> [^1]: like this.\n`,
  "para-fn-line": `plain words\n[^1]: like this.\n`,
};

const isText = (n) => n.nodeName === "#text";
function spots(page) {
  const starts = [];
  const ends = [];
  const visit = (node) => {
    if (isText(node)) {
      for (const m of node.value.matchAll(/\S+/gu)) {
        starts.push({ node, offset: m.index, at: starts.length });
        ends.push({ node, offset: m.index + m[0].length, at: ends.length });
      }
    }
    for (const child of node.childNodes ?? []) visit(child);
  };
  visit(page.main);
  return { starts, ends };
}

(async () => {
  let total = 0;
  const differences = [];
  for (const [name, source] of Object.entries(SOURCES)) {
    if (filter && !new RegExp(filter).test(name)) continue;
    const hp = await head.frames.renderPage(source);
    const bp = await base.frames.renderPage(source);
    const h = spots(hp);
    const b = spots(bp);
    const textOf = (s) => s.starts.map((x, i) => x.node.value.slice(x.offset, s.ends[i].offset)).join("|");
    const sameRender = textOf(h) === textOf(b);
    if (!sameRender) {
      console.log(`## ${name}: rendered words differ\n   head ${textOf(h)}\n   base ${textOf(b)}`);
      continue;
    }
    const cut = (tree, page, s, i, j) => {
      try {
        return tree.copy.rawMarkdownForSelection(source, page.tree.edge(s.starts[i], "start"),
          page.tree.edge(s.ends[j], "end"), { balanceEdges: false });
      } catch (error) {
        return "THROW " + error.message;
      }
    };
    for (let i = 0; i < h.starts.length; i++) {
      for (let j = i; j < h.ends.length; j++) {
        total++;
        const x = cut(head, hp, h, i, j);
        const y = cut(base, bp, b, i, j);
        if (x !== y) {
          const word = (k) => h.starts[k].node.value.slice(h.starts[k].offset, h.ends[k].offset);
          const kind = x !== undefined && y !== undefined && y.includes(x) && x.length < y.length ? "narrower" : "OTHER";
          differences.push({ name, from: word(i), to: word(j), head: x, base: y, kind });
        }
      }
    }
  }
  const by = {};
  for (const d of differences) {
    by[d.name] ??= { narrower: 0, OTHER: 0, other: [], sample: d };
    by[d.name][d.kind]++;
    if (d.kind === "OTHER") by[d.name].other.push(d);
  }
  console.log(`selections compared: ${total}; differences: ${differences.length}; sources: ${Object.keys(SOURCES).length}`);
  // a narrower cut must still start with the first selected word and end with the last one
  const odd = differences.filter((d) => d.kind === "narrower" && !(d.head.includes(d.from) && d.head.endsWith(d.to)));
  console.log(`narrower cuts that do not hold the first word or end on the last word: ${odd.length}`);
  for (const d of odd.slice(0, 12)) console.log(`   ${d.name} ${d.from}..${d.to} head ${JSON.stringify(d.head)}`);
  for (const [name, v] of Object.entries(by)) {
    console.log(`## ${name} source=${JSON.stringify(SOURCES[name])}\n   narrower=${v.narrower} other=${v.OTHER}`);
    const show = v.other.length ? v.other.slice(0, 3) : [v.sample];
    for (const d of show) console.log(`   [${d.kind}] ${d.from}..${d.to}\n      head ${JSON.stringify(d.head)}\n      base ${JSON.stringify(d.base)}`);
  }
})().catch((e) => { console.error(e); process.exit(1); });
