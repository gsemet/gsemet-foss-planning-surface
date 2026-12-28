M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
def mk(ind, *ids):
    return "".join(f"{ind}{M}{i}\n" for i in ids)

a = "test/core/mapping/insertion.test.ts"
b = "test/session/blockReq.requirements.test.ts"
c = "test/page/runtimeBlockEditor.test.ts"

S5_TEST = mk("", "018#S5") + '''test("the final save of a new block of only whitespace writes nothing and ends the edit; a typed one is inserted", async () => {
  const added = { editId: "e2", line: 5, endLine: 5, insertAfterLine: 5 };
  const blank = fixture();
  await blank.send("previewEditOpen", added);
  await blank.send("previewEditSave", { ...added, originalText: "", editedText: "  \\n", final: true });
  assert.equal(blank.document.getText(), MARKDOWN);
  assert.equal(blank.applyCalls.length, 0);
  assert.equal(blank.preview.edits.active, undefined);
  assert.equal(blank.preview.edits.lock.pageEditorOpen, false);

  const typed = fixture();
  await typed.send("previewEditOpen", added);
  await typed.send("previewEditSave", { ...added, originalText: "", editedText: "Hello\\n", final: true });
  assert.equal(typed.document.getText(), `${MARKDOWN}\\nHello\\n`);
  assert.equal(typed.preview.edits.active, undefined);
});

'''

EDITS = [
    (a, mk("", "018#S2") + 'test("lone-CR documents keep CR', mk("", "018#S4") + 'test("lone-CR documents keep CR'),
    (a, mk("  ", "018#S5", "018#S6") + "  test(`${name}: leading blank lines", mk("  ", "018#S6") + "  test(`${name}: leading blank lines"),
    (a, 'test("whitespace-only raw text inserts nothing"', mk("", "018#S5") + 'test("whitespace-only raw text inserts nothing"'),
    (a, "  test(`inserting after a ${name}: middle", mk("  ", "018#S2") + "  test(`inserting after a ${name}: middle"),
    (b, mk("", "034#S6") + 'test("a first save for lines or an insertion point', mk("", "034#S2") + 'test("a first save for lines or an insertion point'),
    (b, mk("", "035#S1", "035#S5") + 'test("a final save with a pin stores it', mk("", "035#S4", "035#S5") + 'test("a final save with a pin stores it'),
    (b, "// @tests_req SwRS-MDOKFSTUDIO-EDIT-013#S1\n", S5_TEST + "// @tests_req SwRS-MDOKFSTUDIO-EDIT-013#S1\n"),
    (c, mk("", "123#S3") + 'test("Cmd/Ctrl+B', mk("", "123#S1") + 'test("Cmd/Ctrl+B'),
    (c, mk("", "039#S1", "039#S3") + 'test("CR 169: a block source that arrives after', mk("", "039#S1") + 'test("CR 169: a block source that arrives after'),
    (c, mk("", "039#S1", "039#S3") + 'test("CR 188', mk("", "039#S1") + 'test("CR 188'),
    (c, mk("", "039#S1", "039#S3") + 'test("CR 169: a block source that arrives with', mk("", "039#S1") + 'test("CR 169: a block source that arrives with'),
]
