P = "test/page/blockReq.requirements.test.ts"
F = "test/page/runtimeFrontmatterEditor.test.ts"
E = "test/integration/realInput/editorWidgets.ts"
R = "// @tests_req SwRS-MDOKFSTUDIO-"
EDITS = [
(P, R + """EDIT-035#S8
test("closing an editor scrolls the page back by the shift applied on opening", () => {""", R + """EDIT-035#S7
test("opening an editor on a page at its very top does not scroll it", () => {
  const harness = createRuntimeHarness();
  harness.windowState.paletteHeight = 44;
  openBlockEditorWithSource(harness);
  harness.flushFrames();
  assert.equal(harness.windowState.scrollY, 0);
});

""" + R + """EDIT-035#S8
// @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S9
test("closing an editor scrolls the page back by the shift applied on opening", () => {"""),
(F, """// @tests_req SwRS-MDOKFSTUDIO-FM-031#S4
test("frontmatter field toolbar adds and removes fields", () => {""", """// @tests_req SwRS-MDOKFSTUDIO-FM-031#S4
""" + R + """EDIT-035#S2
test("frontmatter field toolbar adds and removes fields", () => {"""),
(E, """ * @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S1
 * @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S6
""", """ * @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S1
 * @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S2
 * @tests_req SwRS-MDOKFSTUDIO-EDIT-035#S6
"""),
]
