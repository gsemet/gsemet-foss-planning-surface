M = "test/page/runtimeBlockMoves.test.ts"
I = "test/core/mapping/insertion.test.ts"
P = "test/page/runtimeBlockEditor.test.ts"
B = "test/core/mapping/blockMove.test.ts"
S = "test/session/blockReq.requirements.test.ts"
SEL = "test/page/runtimeBlockSelection.test.ts"
R = "// @tests_req SwRS-MDOKFSTUDIO-"
EDITS = [
(M, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-017#S8
test("T28: edit mode adds""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-017#S8
// @tests_req SwRS-MDOKFSTUDIO-EDIT-017#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-017#S3
test("T28: edit mode adds"""),
(M, """test("T36: the properties point and the Start writing point have no move buttons", () => {""", R + """EDIT-017#S3
test("T36: the properties point and the Start writing point have no move buttons", () => {"""),
(M, """  assert.equal(insertPointAfterLine(withProperties, 0).childElements.length, 1);
""", """  assert.equal(insertPointAfterLine(withProperties, 0).childElements.length, 1);
  assert.equal(insertPointAfterLine(withProperties, 0).childElements[0].textContent, "+");
"""),
(M, """test("T28: the properties section gets an insertion point after line 0", () => {""", R + """EDIT-017#S3
test("T28: the properties section gets an insertion point after line 0", () => {"""),
(M, """test("T28: document-level click and keydown on an insertion point never open a block editor", () => {""", R + """EDIT-017#S6
test("T28: document-level click and keydown on an insertion point never open a block editor", () => {"""),
(M, R + """EDIT-020#S7
test("T36: every body insertion point""", R + """EDIT-020#S7
// @tests_req SwRS-MDOKFSTUDIO-EDIT-020#S1
test("T36: every body insertion point"""),
(M, """test("T36: a click posts the ranges of the block above the bar and of its neighbour", () => {""", R + """EDIT-020#S6
test("T36: a click posts the ranges of the block above the bar and of its neighbour", () => {"""),
(M, """  assert.equal(harness.messages.slice(before).some((message) => message.type === "previewEditOpen"), false);
});

test("T36: a disabled button posts nothing""", """  assert.equal(harness.messages.slice(before).some((message) => message.type === "previewEditOpen"), false);
  assert.equal(insertPointAfterLine(harness, 52).getAttribute("data-sphinx-move-pending"), "true", "the bar is marked");
  harness.dispatchMessage(patchMessage());
  assert.equal(insertPointAfterLine(harness, 52).getAttribute("data-sphinx-move-pending"), null, "the re-render rebuilds the bars");
});

test("T36: a disabled button posts nothing"""),
(M, R + """TRUST-012#S5
test("T36: a refused move says why next to the bar""", R + """TRUST-012#S5
// @tests_req SwRS-MDOKFSTUDIO-EDIT-020#S10
// @tests_req SwRS-MDOKFSTUDIO-EDIT-020#S6
test("T36: a refused move says why next to the bar"""),
(M, """  assert.equal(statusOf(), undefined);
  harness.dispatchMessage(result);
  assert.equal(statusOf()?.textContent, result.reason);
""", """  assert.equal(statusOf(), undefined);
  assert.equal(insertPointAfterLine(harness, 52).getAttribute("data-sphinx-move-pending"), "true");
  harness.dispatchMessage(result);
  assert.equal(statusOf()?.textContent, result.reason);
  assert.equal(insertPointAfterLine(harness, 52).getAttribute("data-sphinx-move-pending"), null, "a refusal clears the mark");
"""),
(M, """test("T37: a refused keyboard move can be retried", () => {""", R + """EDIT-024#S4
test("T37: a refused keyboard move can be retried", () => {"""),
(M, """  harness.dispatchMessage({ type: "previewBlockMoveResult", ...MOVE_IDENTIFIERS, ok: false, reason: "no" });
  harness.dispatchDocument("keydown", altKey("ArrowDown", { target }));""", """  harness.dispatchMessage({ type: "previewBlockMoveResult", ...MOVE_IDENTIFIERS, ok: false, reason: "no" });
  assert.equal((target as RuntimeElement).focusOptions?.preventScroll, true, "the block has the focus");
  const status = insertPointAfterLine(harness, 52).childElements.find((element) =>
    element.className.split(" ").includes("sphinx-preview-move-status"));
  assert.equal(status?.textContent, "no", "the reason shows next to the bar under the block");
  harness.dispatchDocument("keydown", altKey("ArrowDown", { target }));"""),
(SEL, R + """EDIT-027#S6
test("T41 r2: the last selected block's arrows""", R + """EDIT-027#S6
// @tests_req SwRS-MDOKFSTUDIO-EDIT-020#S1
test("T41 r2: the last selected block's arrows"""),
(I, """test("trailing line breaks of the raw text are dropped", () => {
  assert.equal(insert("A\\n", 1, "NEW\\n\\n"), "A\\n\\nNEW\\n");
});""", R + """EDIT-018#S6
test("trailing line breaks of the raw text are dropped", () => {
  assert.equal(insert("A\\n", 1, "NEW\\n\\n"), "A\\n\\nNEW\\n");
  assert.equal(insert("A\\n", 1, "a\\n\\nb"), "A\\n\\na\\n\\nb\\n", "an inner blank line is kept");
});"""),
(I, """  // @tests_req SwRS-MDOKFSTUDIO-EDIT-018#S5
  test(`${name}: leading blank lines""", """  // @tests_req SwRS-MDOKFSTUDIO-EDIT-018#S5
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-018#S6
  test(`${name}: leading blank lines"""),
(P, """test("empty document: Cmd/Ctrl+Enter saves the new block and Escape cancels back to Start writing", () => {""", R + """EDIT-019#S4
test("empty document: Cmd/Ctrl+Enter saves the new block and Escape cancels back to Start writing", () => {"""),
(P, """  textarea.value = "# Hello";
  textarea.dispatch("input");""", """  assert.equal(insertPointsOf(save)[0]!.getAttribute("data-sphinx-preview-editing"), "true", "the button is hidden");
  textarea.value = "# Hello";
  textarea.dispatch("input");"""),
(P, """  assert.ok(field);
  field.dispatch("keydown", { key: "Escape", preventDefault: () => undefined });""", """  assert.ok(field);
  assert.equal(insertPointsOf(cancel)[0]!.getAttribute("data-sphinx-preview-editing"), "true");
  field.dispatch("keydown", { key: "Escape", preventDefault: () => undefined });"""),
(B, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-021#S3
test("swaps two blocks""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-021#S3
// @tests_req SwRS-MDOKFSTUDIO-EDIT-021#S1
// @tests_req SwRS-MDOKFSTUDIO-EDIT-021#S2
test("swaps two blocks"""),
(B, """test("several blank lines between the blocks are kept as they are", () => {
""", R + """EDIT-021#S2
test("several blank lines between the blocks are kept as they are", () => {
  assert.equal(move("A\\n\\n\\nB\\n", [1, 1], [4, 4]), "B\\n\\n\\nA\\n", "two blank lines");
"""),
(B, """test("only the lines from the first block to the second block change", () => {""", R + """EDIT-021#S1
test("only the lines from the first block to the second block change", () => {"""),
(B, """test("reports the new first line of each block", () => {""", R + """EDIT-021#S1
test("reports the new first line of each block", () => {"""),
(S, R + """EDIT-010#S5""", R + """EDIT-023#S9
test("a paste after the closing fence of an include directive is refused and touches nothing", async () => {
  const text = "```{include} other.md\\n```\\n\\nB\\n";
  const run = fixture({ text });
  let written = 0;
  run.hooks.writeClipboard = () => { written += 1; return Promise.resolve(); };
  const results = () => run.of("previewBlocksResult").map(({ op, ok, reason }) => ({ op, ok, reason }));
  await run.send("previewBlocksPaste", { insertAfterLine: 2 });
  assert.deepEqual(results(), [
    { op: "paste", ok: false, reason: "Text cannot be pasted next to a block that comes from an included file." },
  ]);
  assert.equal(run.document.getText(), text);
  assert.equal(written, 0, "the clipboard is untouched");
  await run.send("previewBlocksPaste", { insertAfterLine: 3 });
  assert.equal(results()[1]!.ok, true, "the blank line after the directive takes the paste");
  assert.match(run.document.getText(), /Pasted block\\./u);
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-010#S5"""),
]
