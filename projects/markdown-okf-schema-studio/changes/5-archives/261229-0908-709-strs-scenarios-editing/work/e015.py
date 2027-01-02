S = "test/session/blockReq.requirements.test.ts"
R = "// @tests_req SwRS-MDOKFSTUDIO-"
EDITS = [
(S, R + """EDIT-031#S1
test("the first autosave""", R + """EDIT-034#S2
test("an open or a first save that no longer fits the document is refused and holds nothing", async () => {
  const openStale = "The preview is stale. Refresh it before editing this block.";
  const saveStale = "The preview is stale. Reopen the block before saving.";
  const answersOf = (run: ReturnType<typeof fixture>) => run.of("previewEditSource").map((answer) => answer.error);

  const beyond = fixture();
  await beyond.send("previewEditOpen", { editId: "e1", line: 40, endLine: 41 });
  assert.deepEqual(answersOf(beyond), [openStale]);
  assert.equal(beyond.preview.edits.lock.pageEditorOpen, false, "no page editor is registered");

  const edited = fixture();
  edited.store.applyEdits(edited.document, [{ start: 0, end: 0, text: "New line.\\n\\n" }]);
  await edited.send("previewEditOpen", { editId: "e1", line: 5, endLine: 5 });
  assert.deepEqual(answersOf(edited), [openStale], "the document was edited after the last render");
  assert.equal(edited.preview.edits.lock.pageEditorOpen, false);

  const older = fixture();
  await older.send("previewEditOpen", { editId: "e1", line: 5, endLine: 5, requestId: 0 });
  assert.deepEqual(answersOf(older), ["The preview is out of date. Try again once it has refreshed."]);
  assert.equal(older.preview.edits.lock.pageEditorOpen, false);

  const other = fixture();
  await other.send("previewEditSave", { ...SECOND, originalText: "Not the current source", editedText: "y\\n" });
  assert.deepEqual(answersOf(other), ["The source block changed while it was being edited."]);
  assert.equal(other.document.getText(), MARKDOWN, "nothing is written");

  const revision = fixture();
  await revision.send("previewEditSave", { ...SECOND, editedText: "y\\n", revision: 99 });
  assert.deepEqual(answersOf(revision), [saveStale], "a revision that does not fit");
  assert.equal(revision.document.getText(), MARKDOWN);
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-034#S2
test("a save or a cancel that does not name the held edit is refused and changes nothing", async () => {
  const others = [
    { editId: "e2" }, { line: 3, endLine: 3 }, { endLine: 6 }, { revision: 99 }, { requestId: 99 },
  ];
  for (const change of [...others, { originalText: "Other.\\n" }]) {
    const run = fixture();
    await run.send("previewEditSave", { ...SECOND, editedText: "One.\\n", final: false });
    const held = run.document.getText();
    await run.send("previewEditSave", { ...SECOND, editedText: "Two.\\n", final: false, ...change });
    assert.equal(
      run.of("previewEditSource").at(-1)?.error,
      "The preview block edit is stale. Reopen the block before saving.",
      JSON.stringify(change),
    );
    assert.equal(run.document.getText(), held, JSON.stringify(change));
  }
  for (const change of others) {
    const run = fixture();
    await run.send("previewEditSave", { ...SECOND, editedText: "One.\\n", final: false });
    const held = run.document.getText();
    await run.send("previewEditCancel", { ...SECOND, ...change });
    assert.equal(
      run.of("previewEditSource").at(-1)?.error,
      "The preview block edit is stale. Reopen the block before cancelling.",
      JSON.stringify(change),
    );
    assert.equal(run.document.getText(), held, JSON.stringify(change));
    assert.ok(run.preview.edits.active, "the edit is still held");
  }
});

""" + R + """EDIT-031#S1
test("the first autosave"""),
]
