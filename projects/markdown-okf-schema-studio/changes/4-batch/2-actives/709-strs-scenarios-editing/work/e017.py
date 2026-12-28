F = "test/page/runtimeFrontmatterEditor.test.ts"
S = "test/session/blockReq.requirements.test.ts"
Q = "test/page/fmtableReqFrontmatter.requirements.test.ts"
C = "test/page/runtimeScroll.test.ts"
R = "// @tests_req SwRS-MDOKFSTUDIO-"
EDITS = [
(F, """  const addHarness = createRuntimeHarness({ mapFrontmatter: true });""", """  const addHarness = createRuntimeHarness({ mapFrontmatter: true });
  const sectionRect = () => ({ top: 90, height: 60, bottom: 150 });
  addHarness.frontmatterProperties.rectProvider = sectionRect;"""),
(F, """  assert.equal(addMessage?.fieldValue, "draft");
""", """  assert.equal(addMessage?.fieldValue, "draft");
  assert.equal(addMessage?.pinLine, 1);
  assert.equal(addMessage?.pinViewportTop, 90);
"""),
(F, """  const removeHarness = createRuntimeHarness({ mapFrontmatter: true });
  removeHarness.editModeButton.dispatch("click");""", """  const removeHarness = createRuntimeHarness({ mapFrontmatter: true });
  removeHarness.frontmatterProperties.rectProvider = sectionRect;
  removeHarness.editModeButton.dispatch("click");"""),
(F, """  assert.equal(removeMessage?.fieldName, "lifecycle");
""", """  assert.equal(removeMessage?.fieldName, "lifecycle");
  assert.equal(removeMessage?.pinLine, 1);
  assert.equal(removeMessage?.pinViewportTop, 90);
"""),
(Q, R + """EDIT-035#S5
test("a field save carries""", R + """EDIT-035#S5
// @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S2
test("a field save carries"""),
(C, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S1
test("a final block save carries""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S2
test("a final block save carries"""),
(C, """test("restoreState puts the pinned block's top at the pinned viewport position", () => {""", R + """EDIT-035#S4
test("restoreState puts the pinned block's top at the pinned viewport position", () => {"""),
(S, R + """WORK-027#S3
// @tests_req SwRS-MDOKFSTUDIO-WORK-027#S4
test("the host stores""", R + """EDIT-035#S4
test("the stored pin goes to the first render of the saved version or a later one, once", async () => {
  const run = fixture();
  await run.send("previewEditSave", { ...SECOND, editedText: "Second A.\\n", final: true, pinLine: 12, pinViewportTop: 180 });
  const saved = run.preview.scroll.pendingPin!.minVersion;
  const take = (version: number) => run.manager.scroll.takePendingPin(run.preview, run.document.id, version);
  assert.equal(take(saved - 1), undefined, "a render of an older version does not get it");
  assert.deepEqual(take(saved + 1), { line: 12, viewportTop: 180 });
  assert.equal(take(saved + 1), undefined, "used once");
});

""" + R + """WORK-027#S3
// @tests_req SwRS-MDOKFSTUDIO-WORK-027#S4
test("the host stores"""),
]
