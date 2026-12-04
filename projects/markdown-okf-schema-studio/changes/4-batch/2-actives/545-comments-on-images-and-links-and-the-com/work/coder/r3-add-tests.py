# Appends the round 3 tests. B stands for one backslash of the Markdown source.
B = chr(92)
BB = B + B  # one backslash, as written in a TypeScript string literal


def append(path, block):
    raw = open(path, "rb").read()
    eol = b"\r\n" if b"\r\n" in raw else b"\n"
    body = block.replace("~", BB).encode("utf-8").replace(b"\n", eol)
    open(path, "wb").write(raw.rstrip(b"\r\n") + eol + eol + body)


def insert(path, before, block):
    raw = open(path, "rb").read()
    eol = b"\r\n" if b"\r\n" in raw else b"\n"
    body = block.replace("~", BB).encode("utf-8").replace(b"\n", eol)
    mark = before.encode("utf-8").replace(b"\n", eol)
    assert raw.count(mark) == 1, before
    open(path, "wb").write(raw.replace(mark, body + eol + mark))


# In these blocks "~" is one backslash of the string, "~n" in the source of a test being a line break
# only where written as \n.
insert("test/core/mapping/rawCopy.test.ts", "// @tests_req SwRS-MDOKFSTUDIO-BLOCK-273#S1\ntest(\"a block inside a tab item",
       r'''// @tests_req SwRS-MDOKFSTUDIO-BLOCK-273#S1
test("a backslash that breaks a line stays unshown before a line that shows one further on", async () => {
  const rows: Array<[string, string]> = [
    ["Match~\n`~d+` finds digits.\n", "digits"],
    [":::{note}\nMatch~\n`~d+` finds digits.\n:::\n", "digits"],
    ["> Server:~\n> ~~~~host~share is mounted.\n", "mounted"],
    ["End~\n**~~n** is a newline.\n", "newline"],
    ["End~\n[~~n](u) is a link.\n", "link"],
    // In one list table with a row that ends in a literal backslash, which is read a second way.
    [":::{list-table}\n* - Match~\n    `~d+` finds digits.\n  - y~\n* - two words\n  - z\n:::\n", "digits"],
  ];
  for (const [source, word] of rows) {
    const page = await renderPage(source);
    assert.equal(copyRaw(page, { text: word }, { text: word, offset: "end" }), word, source);
  }
});
''')

append("test/core/comments/inFilePlacement.test.ts", r'''// @tests_req SwRS-MDOKFSTUDIO-REVIEW-226#S1
test("words after a hard-break backslash whose next line shows a backslash take inline markers", async () => {
  // The source, the line of its block, the block's rendered text and the commented word.
  const rows: Array<[string, number, string, string]> = [
    ["Match~\n`~d+` finds digits.\n", 1, "Match\n~d+ finds digits.", "digits"],
    [":::{note}\nMatch~\n`~d+` finds digits.\n:::\n", 2, "Match\n~d+ finds digits.", "digits"],
    ["> Server:~\n> ~~~~host~share is mounted.\n", 1, "Server:\n~~host~share is mounted.", "mounted"],
    ["End~\n**~~n** is a newline.\n", 1, "End\n~n is a newline.", "newline"],
    ["End~\n[~~n](u) is a link.\n", 1, "End\n~n is a link.", "link"],
  ];
  for (const [source, line, text, word] of rows) {
    const after = await place(source, selected(line, text, word));
    assert.ok(after.includes(`${S}${word}${E}`), JSON.stringify(after));
    await assertUnchanged(source, after);
  }
});
''')
