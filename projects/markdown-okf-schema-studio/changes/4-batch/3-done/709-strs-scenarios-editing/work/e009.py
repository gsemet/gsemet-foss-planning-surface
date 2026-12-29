S = "test/session/blockReq.requirements.test.ts"
H = "test/host/previewTiming.test.ts"
EDITS = [
    (S, '''// @tests_req SwRS-MDOKFSTUDIO-EDIT-013#S2
test("a cancelled session''', '''// @tests_req SwRS-MDOKFSTUDIO-EDIT-012#S3
// @tests_req SwRS-MDOKFSTUDIO-EDIT-013#S2
test("a cancelled session'''),
    (S, '''  assert.equal(run.document.getText(), MARKDOWN, "the original text is back");
  assert.equal(run.applyCalls.length, before + 1, "the restore is one ordinary edit");
});''', '''  assert.equal(run.document.getText(), MARKDOWN, "the original text is back");
  assert.equal(run.applyCalls.length, before + 1, "the restore is one ordinary edit");
  assert.equal(run.preview.edits.active, undefined, "the host edit ends");

  // A new block that the autosave inserted goes away with the cancel.
  const insertion = fixture();
  const added = { editId: "e2", line: 5, endLine: 5, insertAfterLine: 5 };
  await insertion.send("previewEditSave", { ...added, originalText: "", editedText: "New block.\\n", final: false });
  assert.match(insertion.document.getText(), /Second paragraph\\.\\n\\nNew block\\.\\n/u);
  await insertion.send("previewEditCancel", added);
  assert.equal(insertion.document.getText(), MARKDOWN, "the inserted text is removed again");
  assert.equal(insertion.preview.edits.active, undefined);
});'''),
    (H, '''// @tests_req SwRS-MDOKFSTUDIO-EDIT-009#S4
''', '''// @tests_req SwRS-MDOKFSTUDIO-EDIT-009#S4
// @tests_req SwRS-MDOKFSTUDIO-EDIT-009#S5
'''),
    (H, '''  host.type(edited("after refresh"));
  host.tick(40);
  await host.settle();
  host.tick(10_000);''', '''  host.type(edited("after refresh"));
  host.tick(40);
  await renderEnded(host, "the render of the edit after the refresh");
  await host.settle();
  host.tick(10_000);'''),
]
