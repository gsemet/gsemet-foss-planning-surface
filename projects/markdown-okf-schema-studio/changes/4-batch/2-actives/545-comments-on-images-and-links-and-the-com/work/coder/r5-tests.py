# Appends the round 5 tests to the two test files, keeping each file's line endings.
import io

ROOT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/test/core/"

PLACEMENT = r'''
const FOOTNOTE = "x[^1]\n\n[^1]: First note.\n\n";
const TERM = "Term\n: First text.\n\n";

// The first reading's inline markers, or its block where that highlights the same text, stay as they are.
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S1
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
test("a further reading never changes what the first one placed", async () => {
  const alert = "[!NOTE]\nCheck the load.";
  const term = "TermFirst text.\n\n: alpha\n\n";
  const math = "alpha plain words\n";
  const table = `${TERM}    > > | alpha | bravo |\n    > - <span>carol</span>\n`;
  // [source, selection, written]
  const rows: Array<[string, CommentSelection, string]> = [
    [`${FOOTNOTE}    > Someone wrote:\n    > > [!NOTE]\n    > > Check the load.\n`, posted(6, 7, alert, 8, 13),
      `    > > [!NOTE]${S}\n    > > Check${E} the load.\n`],
    [`${TERM}    > > : alpha\n`, posted(1, 4, term, 0, 4), `${S}\nTerm${E}\n: First text.\n`],
    [`${TERM}    > > : alpha\n`, selected(4, ": alpha", "alpha"), `First text.${S}\n\n    > > : alpha${E}\n`],
    ["1.  item one\n\n    > > : alpha\n", selected(3, ": alpha", "alpha"), `item one${S}\n\n    > > : alpha${E}\n`],
    [`${TERM}    alpha plain words\n    $$\n    x = 1\n    $$\n`, posted(4, 7, math, 12, 17), `plain ${S}words${E}\n    $$`],
    [`${TERM}    alpha plain words\n    ---\n`, posted(4, 5, "alpha plain words", 12, 17), `plain ${S}words${E}\n    ---`],
    [`${FOOTNOTE}    > - +++\n`, posted(3, 5, "First note.\n+++", 6, 15), `First ${S}note.\n\n    > - +++\n${E}\n`],
    [table, posted(5, 6, "|carol", 0, 6), `bravo ${S}|\n    > - <span>carol</span>\n${E}\n`],
  ];
  for (const [source, selection, written] of rows) {
    const after = await place(source, selection);
    assert.ok(after.includes(written), `${JSON.stringify(after)} holds ${JSON.stringify(written)}`);
  }
});

// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S1
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S4
test("words of a later paragraph that math follows, or under a heading in a list item, take inline markers", async () => {
  const math = "alpha plain words\n";
  const two = "alpha plain\nbravo words\n";
  const under = "    - ## alpha bravo\n      charlie delta\n";
  // [source, selection, written, highlighted]
  const rows: Array<[string, CommentSelection, string, string]> = [
    [`${FOOTNOTE}    alpha plain words\n    $$\n    x = 1\n    $$\n`, posted(5, 8, math, 12, 17),
      `plain ${S}words${E}\n    $$`, "words"],
    [`${FOOTNOTE}    alpha plain words\n    $$x = 1$$\n`, posted(5, 6, math, 6, 17), `alpha ${S}plain words${E}\n`,
      "plain words"],
    [`${FOOTNOTE}    > alpha plain words\n    > $$\n    > x = 1\n    > $$\n`, posted(5, 8, math, 12, 17),
      `plain ${S}words${E}\n    > $$`, "words"],
    [`${TERM}    alpha plain\n    bravo words\n    $$\n    x = 1\n    $$\n`, posted(4, 8, two, 18, 23),
      `bravo ${S}words${E}\n`, "words"],
    [`${FOOTNOTE}${under}`, selected(5, "charlie delta", "charlie"), `alpha bravo${S}\n      charlie${E} delta`, "charlie"],
    [`${TERM}${under}`, selected(4, "charlie delta", "delta"), `charlie ${S}delta${E}\n`, "delta"],
    ["- ## alpha bravo\n  charlie delta\n", selected(1, "charlie delta", "charlie"),
      `alpha bravo${S}\n  charlie${E} delta`, "charlie"],
    // A block end marker of a footnote stands outside the footnotes, so the page showed a badge only.
    ["x[^2]\n\n[^2]: First note\n\n    -|\n\nAfter.\n", posted(3, 5, "First note\n-|", 6, 13),
      `First ${S}note\n\n    -|${E}\n`, "note -|"],
  ];
  for (const [source, selection, written, marked] of rows) {
    const after = await place(source, selection);
    assert.ok(after.includes(written), `${JSON.stringify(after)} holds ${JSON.stringify(written)}`);
    assert.equal(await studio(after), await studio(source), `Studio page of ${JSON.stringify(after)}`);
    assert.equal(await highlighted(after), marked, JSON.stringify(after));
  }
});
'''

COPY = r'''
// A further reading of the lines is tried only where the first one finds no place.
// @tests_req SwRS-MDOKFSTUDIO-BLOCK-273#S1
test("a word keeps its own copy beside lines only a further reading takes", async () => {
  const rows: Array<[string, string]> = [
    ["x[^1]\n\n[^1]: First note.\n\n    > Someone wrote:\n    > > [!NOTE]\n    > > Check the load.\n", "Check"],
    ["Term\n: First text.\n\n    > > : alpha\n", "Term"],
    ["1.  item one\n\n    > > : alpha\n", "alpha"],
  ];
  for (const [source, word] of rows) {
    const page = await renderPage(source);
    assert.equal(copyRaw(page, { text: word }, { text: word, offset: "end" }), word, source);
  }
});
'''

for name, block in (("comments/inFilePlacement.test.ts", PLACEMENT), ("mapping/rawCopy.test.ts", COPY)):
    path = ROOT + name
    text = io.open(path, "r", encoding="utf-8", newline="").read()
    if "\r\n" in text:
        block = block.replace("\n", "\r\n")
    io.open(path, "w", encoding="utf-8", newline="").write(text + block)
    print(name, text.count("\n") + block.count("\n"))
