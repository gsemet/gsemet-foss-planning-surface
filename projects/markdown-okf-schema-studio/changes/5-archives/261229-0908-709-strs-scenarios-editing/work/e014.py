S = "test/session/blockReq.requirements.test.ts"
F = "test/page/runtimeEditorFlush.test.ts"
R = "// @tests_req SwRS-MDOKFSTUDIO-"
EDITS = [
(S, R + """EDIT-031#S1
test("the first autosave""", R + """EDIT-033#S4
test("a page that never reported ready, or a disposed preview, gets no flush request before a switch", async () => {
  const unready = fixture();
  unready.preview.page.readyRequestId = undefined;
  const disposed = fixture();
  disposed.preview.disposed = true;
  for (const run of [unready, disposed]) {
    let switchGoesOn = false;
    void run.manager.edits.flushPageEdits(run.preview).then(() => { switchGoesOn = true; });
    await settle();
    assert.equal(switchGoesOn, true, "the switch goes on without waiting for an answer");
    assert.deepEqual(run.of("previewFlushEdit"), []);
  }
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-033#S8
test("a flushed save the host refuses warns that the text was not saved; another refused save does not", async () => {
  const refused = { line: 5, endLine: 7, originalText: "x\\n", editedText: "y\\n", final: true };
  const flushed = fixture();
  await flushed.send("previewEditSave", { editId: "e1", ...refused, flush: true });
  const reason = flushed.of("previewEditSource")[0]!.error as string;
  assert.equal(reason, "The preview is stale. Reopen the block before saving.");
  assert.equal(flushed.warnings.length, 1);
  const warning = flushed.warnings[0]!;
  assert.ok(warning.startsWith(
    "Markdown OKF-Schema Studio could not save the text you typed in the block at lines 5-7"), warning);
  assert.ok(warning.includes(reason), warning);
  assert.ok(warning.endsWith("That text was not saved."), warning);

  const plain = fixture();
  await plain.send("previewEditSave", { editId: "e1", ...refused });
  assert.equal(plain.of("previewEditSource")[0]!.error, reason, "the editor shows the reason");
  assert.deepEqual(plain.warnings, []);
});

""" + R + """EDIT-031#S1
test("the first autosave"""),
(F, """test("CR 025: a host flush request saves the open editor first, then answers", () => {""", R + """EDIT-033#S4
test("CR 025: a host flush request saves the open editor first, then answers", () => {"""),
(F, """test("CR 025: a host flush request without an open editor only answers", () => {""", R + """EDIT-033#S4
test("CR 025: a host flush request without an open editor only answers", () => {"""),
(F, """test("CR 025: a flushed block save carries the flush flag, a normal save does not", () => {""", R + """EDIT-033#S4
test("CR 025: a flushed block save carries the flush flag, a normal save does not", () => {"""),
(F, """  other.flushTimers();
  assert.equal(other.messages.filter((m) => m.type === "previewEditSave").at(-1)?.flush, undefined);
""", """  other.flushTimers();
  assert.equal(other.messages.filter((m) => m.type === "previewEditSave").at(-1)?.flush, undefined);
  // The save of Done carries no flush field either.
  const done = createRuntimeHarness();
  const box = openBlockEditorWithSource(done);
  box.value = "Typed";
  box.dispatch("input");
  box.dispatch("keydown", { key: "Enter", ctrlKey: true, preventDefault: () => undefined, stopPropagation: () => undefined });
  const save = done.messages.filter((m) => m.type === "previewEditSave").at(-1);
  assert.equal(save?.final, true, "Done posts the final save");
  assert.equal(save?.flush, undefined);
"""),
]
