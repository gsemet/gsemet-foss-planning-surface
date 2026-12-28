C = "test/page/blockEditorInChromium.test.ts"
P = "test/page/runtimeBlockEditor.test.ts"
E = "test/page/runtimeEditorScenarios.test.ts"
T = "test/page/modules/textEditing.test.ts"
S = "test/session/blockReq.requirements.test.ts"
V = "test/visual/scenarioDefinitions1.ts"
EDITS = [
(C, """/**
 * The frame of the block editor, measured in Chromium on the real preview: its border, the font of the
 * text box, and a text box that grows with its text without a scrollbar of its own.
 */""", """/**
 * The block editor in Chromium on the real preview: its frame (border, font of the text box, a text box
 * that grows with its text without a scrollbar of its own) and the browser undo of its key edits.
 */"""),
(C, "async function openParagraphEditor(page: Page): Promise<void> {",
    "async function openParagraphEditor(page: Page, source = \"The paragraph that is edited in this test.\\n\"): Promise<void> {"),
(C, """    originalText: "The paragraph that is edited in this test.\\n",
  });""", """    originalText: source,
  });"""),
(C, """  assert.ok(grown.scrollHeight <= grown.height + 1, "no scrollbar inside the text box");
});""", """  assert.ok(grown.scrollHeight <= grown.height + 1, "no scrollbar inside the text box");
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-015#S3
test("an undo in the text box takes back each key edit of the editor and leaves it open", { timeout: 180_000 }, async (t) => {
  const pagePath = await buildPage(BODY);
  const browser = await launch(t);
  if (!browser) return;
  t.after(() => browser.close());
  const page = await openPage(browser, pagePath);
  await openParagraphEditor(page, "- a\\n");
  const textarea = page.locator(".sphinx-preview-block-editor textarea");
  const select = (start: number, end: number) => textarea.evaluate(
    (element, range) => (element as HTMLTextAreaElement).setSelectionRange(range[0]!, range[1]!), [start, end]);
  // [name, selection, key, value after the key]. The undo command is the one VS Code's key binding runs.
  const edits: Array<[string, [number, number], string, string]> = [
    ["a list item continued with Enter", [3, 3], "Enter", "- a\\n- "],
    ["an indentation by Tab", [3, 3], "Tab", "  - a"],
    ["a marker wrap", [2, 3], "*", "- *a*"],
    ["a palette shortcut", [2, 3], "Control+b", "- **a**"],
  ];
  for (const [name, [start, end], key, edited] of edits) {
    await select(start, end);
    await textarea.press(key);
    assert.equal(await textarea.inputValue(), edited, name);
    await page.evaluate(() => document.execCommand("undo"));
    assert.equal(await textarea.inputValue(), "- a", `the undo of ${name}`);
  }
  assert.equal(await page.locator(".sphinx-preview-block-editor textarea").count(), 1, "the editor stays open");
});"""),
(P, """test("marker wrapping falls back to a direct edit""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-015#S4
test("marker wrapping falls back to a direct edit"""),
(P, """test("marker keys stay native without a selection""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-015#S2
test("marker keys stay native without a selection"""),
(P, """  assert.equal(typeKey(textarea, "*", { metaKey: true }), false);
""", """  assert.equal(typeKey(textarea, "*", { metaKey: true }), false);
  assert.equal(typeKey(textarea, "*", { altKey: true }), false);
"""),
(P, """test("AltGr (ctrlKey and altKey with AltGraph) still wraps the selection, plain Ctrl+Alt does not", () => {""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-015#S2
test("AltGr (ctrlKey and altKey with AltGraph) still wraps the selection, plain Ctrl+Alt does not", () => {"""),
(P, """  assert.equal(textarea.value, "~foo~");
});""", """  assert.equal(textarea.value, "~foo~");
  textarea.setSelectionRange(1, 4);
  assert.equal(typeKey(textarea, "`", { ctrlKey: true, altKey: true, getModifierState: () => true }), true);
  assert.equal(textarea.value, "~`foo`~");
});"""),
(P, """test("Enter in a list item continues the list, and Shift+Enter stays native", () => {""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-015#S4
test("Enter in a list item continues the list, and Shift+Enter stays native", () => {"""),
(T, """  ["> quote|", "> quote\\n> |"],""", """  // @tests_req SwRS-MDOKFSTUDIO-EDIT-014#S4
  ["> quote|", "> quote\\n> |"],"""),
(T, """  ["plain|", undefined],
  ["    code|",""", """  // @tests_req SwRS-MDOKFSTUDIO-EDIT-014#S4
  ["plain|", undefined],
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-014#S4
  ["    code|","""),
(T, """  ["```\\n- a|", undefined],
  ["```\\n  x|",""", """  // @tests_req SwRS-MDOKFSTUDIO-EDIT-014#S6
  ["```\\n- a|", undefined],
  // @tests_req SwRS-MDOKFSTUDIO-EDIT-014#S6
  ["```\\n  x|","""),
(T, """  ["```\\n- a\\n```\\n- b|",""", """  // @tests_req SwRS-MDOKFSTUDIO-EDIT-014#S6
  ["```\\n- a\\n```\\n- b|","""),
(E, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-032#S5""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-014#S7
test("Tab and Enter stay with the text box when no editor rule applies", () => {
  const harness = createRuntimeHarness();
  const textarea = openBlockEditorWithSource(harness);
  // [name, source, selection, key]
  const native: Array<[string, string, [number, number], Record<string, unknown>]> = [
    ["Tab with Ctrl", "- a", [3, 3], { key: "Tab", ctrlKey: true }],
    ["Tab with Cmd", "- a", [3, 3], { key: "Tab", metaKey: true }],
    ["Tab with Alt", "- a", [3, 3], { key: "Tab", altKey: true }],
    ["Tab during a composition", "- a", [3, 3], { key: "Tab", isComposing: true }],
    ["Shift+Enter at the end of a list item", "- a", [3, 3], { key: "Enter", shiftKey: true }],
    ["Enter with Alt", "- a", [3, 3], { key: "Enter", altKey: true }],
    ["Enter during a composition", "- a", [3, 3], { key: "Enter", isComposing: true }],
    ["Enter with a selection", "- abc", [2, 4], { key: "Enter" }],
    ["Enter before the marker", "- a", [0, 0], { key: "Enter" }],
    ["Enter inside the marker", "- a", [1, 1], { key: "Enter" }],
    ["Enter inside an option marker", "- ( ) a", [3, 3], { key: "Enter" }],
  ];
  for (const [name, source, [start, end], init] of native) {
    textarea.value = source;
    textarea.setSelectionRange(start, end);
    let handled = 0;
    textarea.dispatch("keydown", {
      ...init,
      preventDefault: () => { handled += 1; },
      stopPropagation: () => { handled += 1; },
    });
    assert.equal(handled, 0, `${name}: not handled, so Ctrl+Tab still reaches VS Code`);
    assert.equal(textarea.value, source, name);
  }
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-032#S5"""),
(S, """test("a block that changed in the document under the host is reported and the lock is released", async () => {""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-013#S7
test("a block that changed in the document under the host is reported and the lock is released", async () => {"""),
(S, """// @tests_req SwRS-MDOKFSTUDIO-EDIT-010#S5""", """// @tests_req SwRS-MDOKFSTUDIO-EDIT-013#S5
test("a final save of the original text starts no render when no autosave changed the document", async () => {
  const run = fixture();
  let renders = 0;
  run.manager.rendering.refreshPreviewDocument = () => { renders += 1; return Promise.resolve() as never; };
  const unchanged = { ...SECOND, editedText: SECOND.originalText };
  await run.send("previewEditSave", { ...unchanged, final: false });
  assert.ok(run.preview.edits.active, "the edit is held");
  await run.send("previewEditSave", { ...unchanged, final: true });
  assert.equal(renders, 0);
  assert.equal(run.preview.edits.active, undefined);
  assert.equal(run.applyCalls.length, 0);
  assert.deepEqual(run.of("previewEditSource").map((answer) => [answer.done, answer.renderFollows]), [[true, undefined]]);
});

// @tests_req SwRS-MDOKFSTUDIO-EDIT-010#S5"""),
(V, """    listTypingChecks: true,
""", """    // @tests_req SwRS-MDOKFSTUDIO-EDIT-015#S7
    listTypingChecks: true,
"""),
]
