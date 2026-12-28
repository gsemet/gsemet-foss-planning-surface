B = "test/page/blockReq.requirements.test.ts"
E = "test/page/runtimeBlockEditor.test.ts"
EDITS = [
    ("package.json", "out/test/page/insertHoverInChromium.test.js ",
     "out/test/page/insertHoverInChromium.test.js out/test/page/blockEditorFrameInChromium.test.js "),
    (B, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-008#S9
test("the editor frame is a region named""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-008#S8
// @tests_req SwRS-MDOKFSTUDIO-EDIT-008#S9
test("the editor frame is a region named"""),
    (B, '''test("a click inside the editor frame does not reach the document listeners", () => {
  const harness = createRuntimeHarness();
  openBlockEditorWithSource(harness);
  const frame = blockEditorOf(harness.mappings[1]);
  let stopped = 0;
  frame.dispatch("click", { stopPropagation: () => { stopped += 1; } });
  assert.equal(stopped, 1);
});''', '''// @tests_req SwRS-MDOKFSTUDIO-EDIT-008#S6
test("a click inside the editor frame does not reach the document listeners", () => {
  const harness = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(harness);
  const frame = blockEditorOf(harness.mappings[1]);
  let stopped = 0;
  frame.dispatch("click", { stopPropagation: () => { stopped += 1; } });
  assert.equal(stopped, 1);
  // A click on another block is for the page: the unchanged editor closes and the other one opens.
  const posted = harness.messages.length;
  textarea.dispatch("blur");
  harness.dispatchDocument("click", { target: harness.mappings[2], preventDefault: () => undefined });
  assert.deepEqual(harness.messages.slice(posted).filter((message) => message.type === "previewEditOpen")
    .map((message) => message.line), [Number(harness.mappings[2].getAttribute("data-sphinx-source-line"))]);
});'''),
    (E, '''test("block textareas resize on input and preview layout changes", () => {''', '''// @tests_req SwRS-MDOKFSTUDIO-EDIT-008#S12
test("block textareas resize on input and preview layout changes", () => {'''),
    (E, '''  assert.equal(textarea.style.height, `${textarea.scrollHeight}px`);
  for (const [height, resize] of [''', '''  assert.equal(textarea.rows, 1, "one row high at creation");
  assert.equal(textarea.style.height, `${textarea.scrollHeight}px`);
  for (const [height, resize] of ['''),
]
