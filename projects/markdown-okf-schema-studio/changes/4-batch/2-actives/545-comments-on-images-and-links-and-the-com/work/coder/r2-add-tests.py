path = "test/core/comments/inFilePlacement.test.ts"
with open(path, encoding="utf-8", newline="") as f:
    s = f.read()
eol = "\r\n" if "\r\n" in s else "\n"
NL = chr(92) + "n"      # backslash-n as written in a TypeScript string
BS = chr(92) * 2        # an escaped backslash in a TypeScript string
new = '''// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S4
test("an img tag alone in a list-table cell takes its markers just outside it, not around the table", async () => {
  const IMG = '<img src="a.png">';
  const source = `Intro.@n@n:::{list-table}@n* - words here@n  - B@n* - D@n  - ${IMG}@n:::@n@nAfter.@n`;
  const after = await place(source, around(source, "words", IMG));
  assert.ok(after.includes(`Intro.${S}@n@n:::{list-table}`), after);
  assert.ok(after.includes(`  - ${IMG}@n    ${E}@n:::`), after);
  await assertUnchanged(source, after);
  assert.equal(await highlighted(after), "words here B D {img}");
  const backtick = source.replace(":::{list-table}", "```{list-table}").replace("@n:::@n", "@n```@n");
  const fenced = await place(backtick, around(backtick, "words", IMG));
  assert.ok(fenced.includes(`  - ${IMG}${E}@n@`@`@``), fenced);
  assert.equal(await studio(fenced), await studio(backtick));
  assert.equal(await highlighted(fenced), "words here B D {img}");
});

// The list items of an alert keep the lines of their own paragraphs, an `<img>` one included.
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
test("an img tag in a list item of an alert keeps its source line", async () => {
  const { html } = await renderMyst('Intro.@n@n> [!NOTE]@n> - lead@n> - <img src="a.png">@n');
  assert.match(html, /<p data-line="5" data-end-line="5"><img src="a@.png"><@/p>/u);
});

// The text and offsets are those the preview posts for such a table.
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S1
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
test("a list-table row that ends in a literal backslash leaves the other cells their inline markers", async () => {
  const source = "Intro.@n@n:::{list-table}@n* - x@n  - y@b@n* - two words@n  - z zed@n:::@n";
  const text = "@nx@ny@b@n@ntwo words@nz zed@n";
  const cell = (from: number, to: number): CommentSelection => posted(3, 8, text, from, to);
  const rows: Array<[number, number, string, string]> = [
    [11, 16, `* - two ${S}words${E}`, "words"],
    [19, 22, `  - z ${S}zed${E}`, "zed"],
    // The first character of the next row: the highlight also takes the backslash (known limit).
    [7, 16, `  - y${S}@b@n* - two words${E}`, "@b two words"],
  ];
  for (const [from, to, written, marked] of rows) {
    const after = await place(source, cell(from, to));
    assert.ok(after.includes(written), `${JSON.stringify(after)} holds ${JSON.stringify(written)}`);
    assert.equal(await studio(after), await studio(source));
    assert.equal(await highlighted(after), marked);
  }
  // An end on that backslash widens (known limit).
  const whole = await place(source, cell(3, 5));
  assert.ok(whole.includes(`${S}@n:::{list-table}`) && whole.includes(`:::@n${E}`), whole);
});

// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S1
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S2
test("a start on a web address glued to the text before it takes in only what holds it to that text", async () => {
  const url = "https://e.org/x";
  const rows: Array<[string, string, string]> = [
    [`See ab_${url} now.@n`, url, `See ab${S}_${url}${E} now.`],
    [`See ab__${url} now.@n`, url, `See ab${S}__${url}${E} now.`],
    [`See ab${url} now.@n`, url, `See ${S}ab${url}${E} now.`],
    ["See ab_www.e.org now.@n", "www.e.org", `See ab${S}_www.e.org${E} now.`],
    [`- one@n- ab_${url}@n`, url, `- ab${S}_${url}${E}`],
    [`| A | B |@n| - | - |@n| x | ab_${url} |@n`, url, `| x | ab${S}_${url}${E} |`],
  ];
  for (const [source, address, expected] of rows) {
    const after = await place(source, around(source, address));
    assert.ok(after.includes(expected), `${JSON.stringify(after)} holds ${JSON.stringify(expected)}`);
    await assertUnchanged(source, after);
  }
});

// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S1
// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S4
test("a heading in a later paragraph of a footnote or definition list takes markers around its words", async () => {
  for (const head of ["x[^1]@n@n[^1]: First words.", "Term@n: First words."]) {
    const source = `${head}@n@n    ## Head title@n@nAfter.@n`;
    const line = source.split("@n").indexOf("    ## Head title") + 1;
    const after = await place(source, selected(line, "Head title", "title"));
    assert.ok(after.includes(`    ## Head ${S}title${E}@n`), after);
    assert.equal(await studio(after), await studio(source));
    assert.equal(await highlighted(after), "title");
  }
});

'''.replace("@n", NL).replace("@b", BS).replace("@", chr(92)).replace("\n", eol)
anchor = "async function move(source"
assert s.count(anchor) == 1
# Before the helper of the move tests and the comment above it.
at = s.index(anchor)
s = s[:at] + new + s[at:]
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(s)
