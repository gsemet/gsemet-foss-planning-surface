E = "test/page/runtimeEditorScenarios.test.ts"
P = "test/page/runtimeBlockEditor.test.ts"
EDITS = [
(P, """test("arrow boundaries transfer block editing in every direction", () => {""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-016#S3
test("arrow boundaries transfer block editing in every direction", () => {"""),
(P, """test("ArrowUp/ArrowDown inside a wrapped logical line move the caret instead of leaving the block", () => {""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-016#S3
test("ArrowUp/ArrowDown inside a wrapped logical line move the caret instead of leaving the block", () => {"""),
(E, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-032#S5""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-016#S8
test("a page replaced before the save of an arrow move is rendered opens the remembered block", () => {
  const first = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(first, "Current block\\n");
  textarea.value = "Current block, changed\\n";
  textarea.dispatch("input");
  textarea.setSelectionRange(textarea.value.length, textarea.value.length);
  textarea.dispatch("keydown", { key: "ArrowDown", preventDefault: () => undefined });
  assert.equal(first.messages.at(-1)?.final, true, "the save is in flight");

  const next = createRuntimeHarness({ savedState: first.getWebviewState(), previewStatus: "success" });
  next.flushTimers();
  const opens = next.messages.filter((message) => message.type === "previewEditOpen");
  assert.deepEqual(opens.map((message) => message.line), [100], "the editor of the next block is asked for");
  assert.equal(next.getWebviewState().pendingBlockNavigation, undefined, "the entry is cleared");
  next.dispatchMessage({
    type: "previewEditSource",
    documentId: "file:///active.md",
    revision: 7,
    requestId: 11,
    editId: opens[0]!.editId,
    originalText: "Next block\\n",
  });
  const opened = next.createdElements.find((element) => element.tagName === "TEXTAREA");
  assert.ok(opened);
  assert.deepEqual(opened.selectionRange, [0, 0], "with the caret at its start");
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-032#S5"""),
]
