// Round 11, ruling O-108: a later paragraph of a footnote or definition list indented four spaces.
// Prints, for each form, whether inline markers written by hand inside that paragraph keep the Studio
// page and the plain reader's page. Usage, from the worktree root:
// node --import "file:///<tree>/scripts/register-myst-patches.mjs" r11-o108.cjs <tree>
"use strict";
const path = require("node:path");
const tree = process.argv[2];
const MarkdownIt = require(path.join(tree, "node_modules/markdown-it"));
const { renderMyst } = require(path.join(tree, "out/src/core/render/mystRenderer.js"));

const plainReader = new MarkdownIt({ html: true });
const S = "<!-- COMMENT:t_1:start -->";
const E = "<!-- COMMENT:t_1:end -->";
const studio = async (source) => (await renderMyst(source)).html
  .replace(/<(span|div)\b[^>]*\bdata-okf-comment-(?:start|end)="[^"]*"[^>]*><\/\1>/gu, "")
  .replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/gu, "")
  .replace(/>\s+</gu, "><")
  .replace(/\n{2,}/gu, "\n")
  .trim();
const plain = (source) => plainReader.render(source)
  .replace(/<!--\s*COMMENT:[^\s:]+:(?:start|end|thread)\b[\s\S]*?-->/gu, "")
  .replace(/>\s+</gu, "><")
  .trim();

const HEADS = { footnote: "x[^1]\n\n[^1]: First.\n\n    ", "definition list": "Term\n: First.\n\n    " };
const BODIES = {
  "image first": ["", "![alt](a.png)", " tail"],
  "image after text": ["See ", "![alt](a.png)", " now"],
  url: ["See ", "https://example.com/x", " now"],
  autolink: ["See ", "<https://example.com/x>", " now"],
  words: ["Second ", "plain words", " here"],
  "first words": ["", "Second plain", " words here"],
};

(async () => {
  for (const [head, start] of Object.entries(HEADS)) {
    for (const [kind, [before, passage, after]] of Object.entries(BODIES)) {
      const source = `${start}${before}${passage}${after}\n`;
      const marked = `${start}${before}${S}${passage}${E}${after}\n`;
      const html = (await renderMyst(marked)).html;
      const both = html.includes("data-okf-comment-start=\"t_1\"") && html.includes("data-okf-comment-end=\"t_1\"");
      console.log(`${head}, ${kind}: studio=${await studio(marked) === await studio(source) ? "same" : "CHANGED"}`
        + ` both-marker-elements=${both} plain=${plain(marked) === plain(source) ? "same" : "changed"}`
        + ` plain-shows-markers=${/COMMENT:/u.test(plainReader.render(marked))}`);
    }
  }
})();
