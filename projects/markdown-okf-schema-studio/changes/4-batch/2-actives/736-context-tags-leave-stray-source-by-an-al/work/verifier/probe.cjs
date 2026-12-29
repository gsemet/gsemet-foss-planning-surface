// Verifier probe of CR-736. Renders the same documents with the base build and the head build.
// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file> <headRoot> <baseRoot> <scratchDir>
const fs = require("node:fs");
const path = require("node:path");

const [headRoot, baseRoot, scratch] = process.argv.slice(2).map((p) => path.resolve(p));
const load = (root) => ({
  myst: require(path.join(root, "out/src/core/render/mystRenderer.js")),
  pipe: require(path.join(root, "out/src/core/render/renderPipeline.js")),
  fsys: require(path.join(root, "out/src/node-services/nodeFileSystem.js")),
  dom: require(path.join(root, "out/test/core/render/dom.js")),
});
const sides = { base: load(baseRoot), head: load(headRoot) };

/** The real preview flow, on files written to disk, included documents included. */
async function preview(side, name, files) {
  const dir = path.join(scratch, "docs", name);
  fs.mkdirSync(dir, { recursive: true });
  for (const [file, text] of Object.entries(files)) fs.writeFileSync(path.join(dir, file), text);
  const filePath = path.join(dir, "index.md");
  const document = { uri: { scheme: "file", fsPath: filePath }, languageId: "markdown", version: 1,
    getText: () => fs.readFileSync(filePath, "utf8") };
  return (await side.pipe.renderPreviewDocument({ files: side.fsys.createNodeFileSystem(), document, workspaceRoot: scratch,
    requestId: 1, documentIdentity: filePath, isWorkspaceTrusted: () => true })).html;
}

function read(side, html) {
  const { parseHtml, textContent, findElements, hasClass } = side.dom;
  const root = parseHtml(html);
  const panels = findElements(root, (e) => hasClass(e, "myst-context-admonition"));
  return { text: textContent(root).replace(/\s+/gu, " ").trim(), panels: panels.length };
}

const ALERT = "> [!NOTE]\n> Alerted.";
const CASES = {
  "C5-example": `Some text.\n<context>\n${ALERT}\n</context>\n`,
  "C5-blank-lines": `Some text.\n<context>\n\n${ALERT}\n\n</context>\n`,
  "C5-quote": `> Some text.\n> <context>\n> ${ALERT.replaceAll("\n", "\n> ")}\n> </context>\n`,
  "C5-quote-blank": "> Some text.\n> <context>\n>\n> Held.\n>\n> </context>\n\nAfter.\n",
  "C5-quote-list": "> Some text.\n> <context>\n>\n> - Held.\n>\n> </context>\n",
  "C5-list-blank": "- Some text.\n  <context>\n\n  Held.\n\n  </context>\n",
  "C5-list-nested-tags": "- Some text.\n  <outer>\n  <inner>\n\n  Held.\n\n  </inner>\n  </outer>\n",
  "C5-list-item": `- Some text.\n  <context>\n  ${ALERT.replaceAll("\n", "\n  ")}\n  </context>\n`,
  "C5-nested": `Some text.\n<outer>\n<inner>\n${ALERT}\n</inner>\n</outer>\n`,
  "C5-card": `Some text.\n<context>\n:::{card} Title\n${ALERT}\n:::\n</context>\n\nAfter.\n`,
  "C5-card-blank": `Some text.\n<context>\n\n:::{card} Title\n\nBefore.\n\n${ALERT}\n\n:::\n\n</context>\n\nAfter.\n`,
  "C5-after-list": `Some text.\n<context>\n\n- Alerted.\n\n</context>\n\nAfter.\n`,
  "C5-crlf": `Some text.\r\n<context>\r\n> [!NOTE]\r\n> Alerted.\r\n</context>\r\n`,
  "C6-unpaired": "Held.\n\n</context>\n",
  "C6-in-sentence": "See <context> here.\n\n</context>\n",
  "C6-later-pair": "See <context> here.\n\n</context>\n\n<context>\n\nHeld.\n\n</context>\n",
  "C6-later-pair-after-hidden": "Some text.\n<context>\n\nOne.\n\n</context>\n\n<context>\n\nTwo.\n\n</context>\n",
  "C6-second-close": "Some text.\n<context>\n\n</context>\n\n</context>\n",
  "C6-other-name": "Some text.\n<other>\n\n</context>\n",
  "gap-list-lazy": "- item\n<context>\n\nHeld.\n\n</context>\n",
  "gap-quote-lazy": "> quoted\n<context>\n\nHeld.\n\n</context>\n",
  "gap-line-holds-more": "Some text.\n<context> more\n\nHeld.\n\n</context>\n",
  "gap-underscore": "Some text.\n<my_tag>\n\nHeld.\n\n</my_tag>\n",
  "gap-card-no-blank": `<context>\n:::{card} Title\n${ALERT}\n:::\n</context>\n\nAfter.\n`,
  "gap-card-plain": "<context>\n:::{card} Title\nBody.\n:::\n</context>\n\nAfter.\n",
  "label": "Some text.\n<context>\n\nHeld.\n\n(here)=\n</context>\n\nAfter words.\n\nSecond words.\n",
  "known-open-blank-close-stuck": "<context>\n\nHeld.\n</context>\n",
  "panel-kept": "<context>\nIntro.\n:::{note}\nBody.\n:::\nOutro.\n</context>\n",
};
const INCLUDED = ["C5-quote-blank", "C5-list-blank", "C5-example", "C5-blank-lines", "C5-quote", "C5-list-item", "C5-nested", "C5-card", "C6-unpaired", "C6-in-sentence", "C6-later-pair"];

(async () => {
  const jobs = Object.entries(CASES).map(([name, source]) => [name, { "index.md": source }]);
  for (const name of INCLUDED) jobs.push([`C7-included-${name}`, { "index.md": "Top.\n\n```{include} part.md\n```\n\nBottom.\n", "part.md": CASES[name] }]);
  for (const [name, files] of jobs) {
    const out = {};
    const html = {};
    for (const [side, mod] of Object.entries(sides)) {
      html[side] = await preview(mod, name, files);
      out[side] = read(mod, html[side]);
      fs.writeFileSync(path.join(scratch, "docs", name, `${side}.html`), html[side]);
    }
    const same = out.base.text === out.head.text && out.base.panels === out.head.panels;
    console.log(`## ${name}${same ? "  (same text and panels on both)" : ""}`);
    console.log(`  base panels=${out.base.panels} | ${out.base.text}`);
    console.log(`  head panels=${out.head.panels} | ${out.head.text}`);
    if (name === "label") {
      for (const side of ["base", "head"]) {
        const found = html[side].match(/<[a-z0-9]+[^>]*\bid="here"[^>]*>[^<]{0,40}/u);
        const at = html[side].indexOf('id="here"');
        console.log(`  ${side} after anchor: ${html[side].slice(at, at + 420).replace(/\n/gu, "\\n")}`);
        console.log(`  ${side} id=here: ${found ? found[0].replace(/\sdata-(?!line)[a-z-]+="[^"]*"/gu, "") : "none"}`);
      }
    }
  }
})();
