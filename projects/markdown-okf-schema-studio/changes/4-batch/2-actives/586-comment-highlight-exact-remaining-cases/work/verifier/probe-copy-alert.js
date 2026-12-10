// node probe-copy-alert.js <compiled root> <out dir name>: "Copy as Markdown" of a word under a heading
// that opens a tight list item, at top level, in a note and in each GitHub alert, balanceEdges off and on.
const path = require("node:path");
const [root, outName] = process.argv.slice(2);
const { copyRaw, renderPage } = require(path.resolve(root, outName, "test/core/mapping/rawCopyFrames.js"));
const CASES = [
  ["heading-item-top", "- ## Title\n  plain words\n- two\n"],
  ["heading-item-note", ":::{note}\n- ## Title\n  plain words\n- two\n:::\n"],
  ...["NOTE", "TIP", "IMPORTANT", "WARNING", "CAUTION"].map((kind) => [
    "heading-item-alert-" + kind.toLowerCase(),
    `> [!${kind}]\n> - ## Title\n>   plain words\n> - two\n`,
  ]),
];
(async () => {
  for (const [name, source] of CASES) {
    const page = await renderPage(source);
    const out = [false, true].map((balanceEdges) => {
      try {
        return JSON.stringify(copyRaw(page, { text: "words" }, { text: "words", offset: "end" }, { balanceEdges }));
      } catch (error) {
        return "error: " + String(error).split("\n")[0];
      }
    });
    console.log(`${name}: off=${out[0]} on=${out[1]}`);
  }
})();
