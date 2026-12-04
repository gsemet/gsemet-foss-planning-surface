// The render of documents with no comment marker, head against base: node --import
// <head>/scripts/register-myst-patches.mjs render.cjs <head root> <base root>
"use strict";
const path = require("node:path");
const [headRoot, baseRoot] = process.argv.slice(2);
const load = (root) => require(path.resolve(root, "out/src/core/render/mystRenderer")).renderMyst;
const head = load(headRoot);
const base = load(baseRoot);
const H = '<img src="a.png">';
const DOCS = {
  "list-img": `- ${H}\n- words\n`,
  "list-img-two": `- ${H}\n  ${H}\n- words\n`,
  "list-img-after-words": `- first words\n\n  ${H}\n\n- last\n`,
  "list-img-caption": `- ${H} caption\n- words\n`,
  "list-img-second-line": `- words\n  ${H}\n- last\n`,
  "list-kbd": "- <kbd>x</kbd> and words\n- last\n",
  "list-span-two": "- <span>a</span>\n  <span>b</span>\n",
  "alert-list-img": `> [!NOTE]\n> intro\n>\n> - ${H}\n> - words\n`,
  "alert-list-img-first": `> [!NOTE]\n> - ${H}\n> - words\n`,
  "quote-list-img": `> - ${H}\n> - words\n`,
  "note-list-img": `:::{note}\n- ${H}\n- words\n:::\n`,
  "listtable-img": `:::{list-table}\n* - ${H}\n  - words\n:::\n`,
  "nested-list-img": `- top\n  - ${H}\n  - words\n`,
  "ordered-list-img": `1. one\n2. ${H}\n3. three\n`,
  "frontmatter-list-img": `---\ntitle: T\n---\n\n- ${H}\n- words\n`,
  "bare-urls": "see https://e.org/a_(b), (www.example.com). and abhttps://e.org/x or _https://e.org/y_\n",
  "pipe-img": `| A |\n| - |\n| ${H} |\n`,
  "own-img": `${H}\n\n> ${H}\n`,
};
(async () => {
  let different = 0;
  for (const [name, source] of Object.entries(DOCS)) {
    const x = (await head(source)).html;
    const y = (await base(source)).html;
    if (x === y) continue;
    different += 1;
    console.log(`## ${name} ${JSON.stringify(source)}\n   head ${JSON.stringify(x)}\n   base ${JSON.stringify(y)}`);
  }
  console.log(`documents: ${Object.keys(DOCS).length}; render differs: ${different}`);
})().catch((e) => { console.error(e); process.exit(1); });
