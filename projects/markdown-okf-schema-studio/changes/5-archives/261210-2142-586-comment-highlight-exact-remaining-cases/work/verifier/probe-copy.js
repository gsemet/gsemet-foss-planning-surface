// Verifier probe of "Copy as Markdown": node probe-copy.js <compiled root> <out dir name>
const path = require("node:path");
const [root, outName] = process.argv.slice(2);
const { copyRaw, renderPage } = require(path.resolve(root, outName, "test/core/mapping/rawCopyFrames.js"));
const FN = "x[^1]\n\n";
const CASES = [
  ["footnote-word", FN + "[^1]: The first note.\n", "first"],
  ["footnote-first-word", FN + "[^1]: The first note.\n", "The"],
  ["literal-backslash-before-raw", "some plain words here\\\n<div>raw</div>\n", "plain"],
  ["literal-backslash-last-word", "some plain words here\\\n<div>raw</div>\n", "here\\"],
  ["indented-heading", "1. item\n\n    ## Head title\n", "title"],
  ["heading-in-item", "- ## Title\n  plain words\n", "words"],
  ["heading-in-item-loose", "- ## Title\n\n  plain words\n", "words"],
  ["before-math", "plain words\n$$\nx = 1\n$$\n", "words"],
  ["before-math-item", "- one\n\n  plain words\n  $$\n  x = 1\n  $$\n", "words"],
  ["tight-item", "- first words here\n  and second line\n- two\n", "second"],
  ["bare-table", "Alpha | Beta\n--- | ---\none | two\n", "two"],
  ["quoted-table", "> | alpha | bravo |\n> | --- | --- |\n> | one | two |\n", "two"],
  ["kbd-item", "- <kbd>Ctrl</kbd> first words\n  and second line\n- two\n", "second"],
  ["code-over-lines", "run `just\ncheck` now please\n", "please"],
  ["math-over-lines", "math $x +\ny$ and words\n", "words"],
  ["code-over-lines-item", "- run `just\n  check` now please\n- two\n", "please"],
];
(async () => {
  for (const [name, source, word] of CASES) {
    const page = await renderPage(source);
    let copied;
    try {
      copied = copyRaw(page, { text: word }, { text: word, offset: "end" });
    } catch (error) {
      copied = "error: " + String(error).split("\n")[0];
    }
    console.log(`${name}: word=${JSON.stringify(word)} copied=${JSON.stringify(copied)}`);
  }
  const link = await renderPage("[docs](b.md) ![x](y.png)\n");
  console.log("link-to-image: html=" + JSON.stringify(String(link.html ?? "").slice(0, 200)));
})();
