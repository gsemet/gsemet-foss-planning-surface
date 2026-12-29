S = "test/session/blockReq.requirements.test.ts"
EDITS = [
(S, """  assert.match(held.document.getText(), /Other A\\./u);
""", """  assert.match(held.document.getText(), /Other A\\./u);

  // A change of the same length leaves the block's range inside the document: the text alone tells.
  const same = fixture();
  await same.send("previewEditSave", { ...SECOND, editedText: "Second A.\\n", final: false });
  const at = same.document.getText().indexOf("Second A.");
  await same.store.applyEdits(same.document, [{ start: at, end: at + "Second".length, text: "Latest" }]);
  await same.send("previewEditSave", { ...SECOND, editedText: "Second B.\\n", final: false });
  assert.equal(same.of("previewEditSource").at(-1)!.error, "The source block changed while it was being edited.");
  assert.equal(same.preview.edits.active, undefined);
  assert.match(same.document.getText(), /Latest A\\./u);
"""),
]
