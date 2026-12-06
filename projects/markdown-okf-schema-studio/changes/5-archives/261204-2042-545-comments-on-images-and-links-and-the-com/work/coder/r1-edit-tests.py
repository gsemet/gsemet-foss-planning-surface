import io
path = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545/test/core/comments/inFilePlacement.test.ts"
text = io.open(path, encoding="utf-8", newline="").read()

def edit(old, new):
    global text
    assert text.count(old) == 1, old
    text = text.replace(old, new)

edit('import { readThreadSource } from "../../../src/core/comments/inFileSource";\n',
     'import { readThreadSource } from "../../../src/core/comments/inFileSource";\nimport { planDelete } from "../../../src/core/comments/inFileThreads";\n')

start = text.index('// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2\ntest("a footnote of one word or one image')
end = text.index('// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S3\n// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S4\ntest("a passage over several blocks')

NEW = r'''// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
test("a footnote definition of one token, or of one token and a title, widens around the block (known limit)", async () => {
  // A plain CommonMark reader takes such a definition for a link reference definition: no marker
  // fits beside it without changing what that reader shows.
  const rows: Array<[string, string, string]> = [
    ["x[^1]\n\n[^1]: ![alt](a.png)\n", "alt", `${S}\n[^1]: ![alt](a.png)\n${E}`],
    ["x[^1]\n\n[^1]: <https://example.com/x>\n", "example", `${S}\n[^1]: <https://example.com/x>\n${E}`],
    ["x[^1]\n\n[^1]: Word.\n", "Word", `${S}\n[^1]: Word.\n${E}`],
    ["x[^1]\n\n[^1]: See (accessed today)\n", "accessed", `${S}\n[^1]: See (accessed today)\n${E}`],
    ["x[^1]\n\n[^1]: https://e.org/x (accessed today)\n", "accessed", `${S}\n[^1]: https://e.org/x (accessed today)\n${E}`],
    // The widening takes in the whole quote around the definition.
    ["> x[^1]\n>\n> [^1]: <https://example.com/x>\n", "example", `${S}\n> x[^1]\n>\n> [^1]: <https://example.com/x>\n${E}`],
  ];
  for (const [source, from, expected] of rows) {
    const after = await place(source, around(source, from));
    assert.ok(after.includes(expected), `${JSON.stringify(after)} holds ${JSON.stringify(expected)}`);
    assert.equal(plain(after), plain(source));
  }
});

/** The text the Studio page shows between the two markers of the new thread, an image as `{img}`. */
async function highlighted(source: string): Promise<string> {
  const { html } = await renderMyst(source);
  const between = /data-okf-comment-start="t_1"[^>]*><\/\w+>([\s\S]*?)<(?:span|div)\b[^>]*data-okf-comment-end="t_1"/u.exec(html)?.[1];
  assert.ok(between !== undefined, `no highlight for ${JSON.stringify(source)}`);
  const shown = between.replace(/<img\b[^>]*>/giu, "{img}");
  return textContent(parseHtml(shown)).replace(/\s+/gu, " ").trim();
}

/** The page's selection of `words` in a block of `text` on the lines from `line`. */
function selected(line: number, text: string, words: string): CommentSelection {
  const from = text.indexOf(words);
  assert.ok(from >= 0, `${words} in ${text}`);
  return posted(line, line + text.split("\n").length - 1, text, from, from + words.length);
}

// A plain reader shows a paragraph indented four spaces or more as code, so it also shows the markers
// inside it (a known limit); the Studio page is unchanged.
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S1
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S4
test("plain words of a later indented paragraph of a footnote or definition list take markers around exactly them", async () => {
  const line = "Second plain words here";
  const two = "Second plain words here\nmore words now";
  const foot = `x[^1]\n\n[^1]: First.\n\n    ${line}\n`;
  const long = "x[^1]\n\n[^1]: First words here.\n\n    Second plain words here\n    more words now\n\n    Third paragraph.\n";
  const list = `Term\n: First.\n\n    ${line}\n`;
  const code = "Second `plain words` here";
  const exact = `Second ${S}plain words${E} here`;
  // [source, selection, written, highlighted]
  const rows: Array<[string, CommentSelection, string, string]> = [
    [foot, selected(5, line, "plain words"), `    ${exact}`, "plain words"],
    [foot.replace(/\n/gu, "\r\n"), selected(5, line, "plain words"), `    ${exact}\r\n`, "plain words"],
    [`x[^1]\n\n> [^1]: First.\n>\n>     ${line}\n`, selected(5, line, "plain words"), `>     ${exact}`, "plain words"],
    [`x[^1]\n\n[^1]: First.\n\n      ${line}\n`, selected(5, line, "plain words"), `      ${exact}`, "plain words"],
    [`x[^1]\n\n[^1]: First.\n\n    ${code}\n`, selected(5, line, "words"), `Second ${S}\`plain words\`${E} here`,
      "plain words"],
    [long, selected(5, two, "more words"), `here${S}\n    more words${E} now`, "more words"],
    [long, selected(8, "Third paragraph.", "paragraph"), `Third ${S}paragraph${E}.`, "paragraph"],
    [list, selected(4, line, "plain words"), `    ${exact}`, "plain words"],
    [list.replace(/\n/gu, "\r\n"), selected(4, line, "plain words"), `    ${exact}\r\n`, "plain words"],
    [`> Term\n> : First.\n>\n>     ${line}\n`, selected(4, line, "plain words"), `>     ${exact}`, "plain words"],
    [`Term\n: First.\n\n     ${line}\n`, selected(4, line, "plain words"), `     ${exact}`, "plain words"],
    [`::::{grid}\n:::{grid-item}\n${list}:::\n::::\n`, selected(6, line, "plain words"), `    ${exact}`, "plain words"],
    // The first character of such a paragraph in a definition list.
    [list, selected(4, line, "Second"), `First.${S}\n\n    Second${E} plain`, "Second"],
  ];
  for (const [source, selection, written, marked] of rows) {
    const after = await place(source, selection);
    assert.ok(after.includes(written), `${JSON.stringify(after)} holds ${JSON.stringify(written)}`);
    assert.equal(await studio(after), await studio(source), `Studio page of ${JSON.stringify(after)}`);
    assert.equal(await highlighted(after), marked, JSON.stringify(after));
    assert.match(visible(after), /COMMENT:t_1:end/u);
    const unmarked = plain(after).split("&lt;!-- COMMENT:t_1:start --&gt;").join("")
      .split("&lt;!-- COMMENT:t_1:end --&gt;").join("");
    assert.equal(unmarked.replace(/\n{2,}/gu, "\n"), plain(source).replace(/\n{2,}/gu, "\n"));
  }
});

// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
test("in a later indented paragraph, an end on an image or a URL and a footnote start can widen (known limit)", async () => {
  const image = "x[^1]\n\n[^1]: First.\n\n    See ![alt](a.png) now\n";
  const url = "Term\n: First.\n\n    See https://example.com/x now\n";
  for (const [source, from, expected] of [
    [image, "alt", `${S}\n[^1]: First.\n\n    See ![alt](a.png) now\n${E}`],
    [url, "example", `${S}\nTerm\n: First.\n\n    See https://example.com/x now\n${E}`],
  ] as const) {
    const after = await place(source, around(source, from));
    assert.ok(after.includes(expected), `${JSON.stringify(after)} holds ${JSON.stringify(expected)}`);
    assert.equal(plain(after), plain(source));
  }
  // The start of the paragraph after a one-token definition line, which takes no marker: the start
  // goes before the footnote definition.
  const foot = "x[^1]\n\n[^1]: First.\n\n    Second plain words here\n";
  const after = await place(foot, selected(5, "Second plain words here", "Second plain"));
  assert.ok(after.includes(`${S}\n[^1]: First.\n\n    Second plain${E} words`), after);
  assert.equal(await studio(after), await studio(foot));
  assert.equal(await highlighted(after), "Footnotes First. Second plain");
});

// An image is one character of the page's text: U+E000.
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S4
test("an img tag that is a block of raw HTML of its own takes markers around exactly the selection", async () => {
  const IMG = "<img src=\"a.png\" alt=\"alt\">";
  const image = "\ue000";
  const before = (line: number): CommentSelection =>
    ({ kind: "range", start: edge(1, "Before.", 0), end: edge(line, image, 1) });
  const alone = (line: number): CommentSelection => posted(line, line, image, 0, 1);
  const top = `Before.\n\n${IMG}\n\nAfter.\n`;
  const quote = `Before.\n\n> ${IMG}\n\nAfter.\n`;
  const twice = `Before.\n\n${IMG}\n\n${IMG}\n\nAfter.\n`;
  const outer = `${S}\nBefore.`;
  // [source, selection, written, highlighted]
  const rows: Array<[string, CommentSelection, string, string]> = [
    [top, alone(3), `${S}${IMG}${E}`, "{img}"],
    [top, before(3), `${outer}\n\n${IMG}\n${E}`, "Before. {img}"],
    [top.replace(/\n/gu, "\r\n"), before(3), `${IMG}\r\n${E}`, "Before. {img}"],
    [quote, alone(3), `> ${S}${IMG}${E}`, "{img}"],
    [quote, before(3), `${outer}\n\n> ${IMG}\n> ${E}`, "Before. {img}"],
    [`Before.\n\n> > ${IMG}\n`, before(3), `> > ${IMG}\n> > ${E}`, "Before. {img}"],
    [`Before.\n\n  ${IMG}\n`, before(3), `  ${IMG}\n  ${E}`, "Before. {img}"],
    [`Before.\n\n:::{note}\n${IMG}\n:::\n`, before(4), `${IMG}${E}\n:::`, "Before. Note{img}"],
    [`Before.\n\n> [!NOTE]\n> ${IMG}\n`, before(4), `> ${IMG}${E}`, "Before. Note{img}"],
    [`Before.\n\n- one\n\n- ${IMG}\n\n- three\n`, posted(5, 5, image, 0, 1), `- ${S}${IMG}${E}`, "{img}"],
    [`- one\n\n  ${IMG}\n\nAfter.\n`, alone(3), `  ${S}${IMG}${E}`, "{img}"],
    [`Before.\n\n<IMG SRC="a.png">\n`, before(3), `<IMG SRC="a.png">\n${E}`, "Before. {img}"],
    [`Before.\n\n<img src="a.png"\n  alt="alt">\n`, before(3), `alt="alt">${E}`, "Before. {img}"],
    // Two tags that the page shows in one paragraph, a marker between them.
    [twice, before(3), `${outer}\n\n${IMG}\n${E}\n\n${IMG}`, "Before. {img}"],
    [twice, alone(3), `${S}${IMG}${E}\n\n${IMG}`, "{img}"],
    [twice, alone(5), `${IMG}\n\n${S}${IMG}${E}`, "{img}"],
  ];
  for (const [source, selection, written, marked] of rows) {
    const after = await place(source, selection);
    assert.ok(after.includes(written), `${JSON.stringify(after)} holds ${JSON.stringify(written)}`);
    await assertUnchanged(source, after);
    assert.equal(await highlighted(after), marked, JSON.stringify(after));
    // Delete gives the document back.
    const { threads } = await readThreadSource(after);
    assert.equal(applyTextEdits(after, planDelete(after, threads[0]!)!), source);
  }
});

'''
text = text[:start] + NEW + text[end:]
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("ok")
