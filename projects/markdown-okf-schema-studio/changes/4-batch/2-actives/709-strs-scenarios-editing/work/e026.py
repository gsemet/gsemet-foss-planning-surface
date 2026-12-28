M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
E = "test/page/runtimeEditPalette.test.ts"
P = "test/page/runtimePaletteActions.test.ts"
EDITS = [
    # 076 S1, S3: the key also closes an open picker and keeps the editor open
    (E, M + "076#S2\ntest(\"T23: Ctrl+Shift+M focuses the select",
     M + "076#S1\n" + M + "076#S2\n" + M + "076#S3\ntest(\"T23: Ctrl+Shift+M focuses the select"),
    (E, """  assert.equal(select.getAttribute("title"), "Palette buttons (Ctrl+Shift+M)");
  select.focusOptions = undefined;
  textarea.dispatch("keydown", { key: "M", code: "KeyM", ctrlKey: true, shiftKey: true, preventDefault: () => undefined });
  assert.equal((select.focusOptions as FocusOptions | undefined)?.preventScroll, true);
""", """  assert.equal(select.getAttribute("title"), "Palette buttons (Ctrl+Shift+M)");
  select.focusOptions = undefined;
  paletteButton(harness, "heading").dispatch("click", { preventDefault: () => undefined });
  assert.ok(paletteMenu(harness), "a picker is open");
  textarea.dispatch("keydown", { key: "M", code: "KeyM", ctrlKey: true, shiftKey: true, preventDefault: () => undefined });
  assert.equal((select.focusOptions as FocusOptions | undefined)?.preventScroll, true);
  assert.equal(paletteMenu(harness), undefined, "the open picker is closed");
  assert.equal(harness.mappings[1].getAttribute("data-sphinx-preview-editing"), "true", "the editor stays open");
"""),
    # 076 S4: the mode stays
    (E, "test(\"T23: opening and dismissing the select without a change hands the focus back\"",
     M + "076#S4\ntest(\"T23: opening and dismissing the select without a change hands the focus back\""),
    (E, """  assert.equal(harness.messages.length, count, "nothing posted, nothing saved");
""", """  assert.equal(harness.messages.length, count, "nothing posted, nothing saved");
  assert.equal(paletteOf(harness)!.getAttribute("data-palette-mode"), "gfm", "the mode is unchanged");
"""),
    (E, "test(\"T23: Escape on the select returns to the text box",
     M + "076#S4\n" + M + "076#S5\ntest(\"T23: Escape on the select returns to the text box"),
    (E, """  select.dispatch("focus");
  textarea.focusOptions = undefined;
  let prevented = false;
""", """  select.dispatch("focus");
  textarea.focusOptions = undefined;
  let composed = false;
  select.dispatch("keydown", { key: "Escape", isComposing: true, preventDefault: () => { composed = true; } });
  select.dispatch("keydown", { key: "Enter", ctrlKey: true, isComposing: true, preventDefault: () => { composed = true; } });
  assert.equal(composed, false, "a key of a composition is left to the browser");
  assert.equal(textarea.focusOptions, undefined);
  assert.equal(finalSaves(harness), 0);
  let prevented = false;
"""),
    (E, """  select.dispatch("keydown", { key: "Enter", ctrlKey: true, preventDefault: () => undefined });
  assert.equal(finalSaves(harness), 1);
""", """  assert.equal(paletteOf(harness)!.getAttribute("data-palette-mode"), "gfm", "the mode is unchanged");
  assert.equal(harness.messages.some((message) => message.type === "previewPaletteModeChanged"), false);
  select.dispatch("keydown", { key: "Enter", ctrlKey: true, preventDefault: () => undefined });
  assert.equal(finalSaves(harness), 1);
"""),
    # 072 S5 and S4
    (E, """test("T23: a mode change does not save the block""", M + """072#S5
test("choosing MyST in the strict mode rebuilds the buttons at once and keeps the typed text", () => {
  const harness = createRuntimeHarness({ initialPaletteMode: "strict" });
  const textarea = openBlockEditorWithSource(harness);
  const shown = () => paletteOf(harness)!.childElements.map((child) => child.getAttribute("data-edit-action"));
  assert.equal(shown().includes("admonition"), false);
  textarea.value = "Typed text.";
  textarea.focusOptions = undefined;
  choosePaletteMode(harness, "myst");
  assert.ok(shown().includes("admonition"), "the MyST buttons are shown");
  assert.equal(paletteSelect(harness).value, "myst");
  assert.equal(textarea.value, "Typed text.");
  assert.equal((textarea.focusOptions as FocusOptions | undefined)?.preventScroll, true, "the focus stays in the text box");
  assert.equal(harness.messages.some((message) => message.type === "previewEditSave"), false);
});

""" + M + """072#S4
test("the palette of an editor opened from an insert point lists a paragraph editor's buttons in each mode", () => {
  const buttonsOf = (harness: RuntimeHarness) => paletteOf(harness)!.childElements
    .filter((child) => child.tagName !== "SELECT")
    .map((child) => child.getAttribute("data-edit-action"));
  for (const mode of ["strict", "gfm", "myst"] as const) {
    const paragraph = createRuntimeHarness({ initialPaletteMode: mode });
    openBlockEditorWithSource(paragraph);
    const inserted = createRuntimeHarness({ initialPaletteMode: mode });
    inserted.editModeButton.dispatch("click");
    insertPointAfterLine(inserted, 52).childElements[0].dispatch("click", {
      preventDefault: () => undefined,
      stopPropagation: () => undefined,
    });
    sourceReply(inserted, "");
    assert.deepEqual(buttonsOf(inserted), buttonsOf(paragraph), mode);
    assert.equal(paletteOf(inserted)!.getAttribute("data-palette-mode"), mode);
  }
});

test("T23: a mode change does not save the block"""),
    # 072 S8
    (P, """test("T35: every inline cell button keeps the focus""", M + """072#S8
test("the cell formatting group holds the buttons of the mode and no mode select", () => {
  const gfm = ["bold", "color", "colorCode", "emoji", "inlineCode", "italic", "kbd", "link", "strikethrough"];
  for (const [mode, expected] of [["gfm", gfm], ["myst", [...gfm, "roleKbd", "sub", "sup"].sort()]] as const) {
    const harness = createRuntimeHarness({ initialPaletteMode: mode });
    openTableCellEditorForTab(harness);
    const group = cellGroup(harness)!;
    assert.deepEqual(group.childElements.map((child) => child.getAttribute("data-edit-action")).sort(), [...expected], mode);
    assert.equal(group.childElements.some((child) => child.tagName === "SELECT"), false, "no mode select");
  }
});

test("T35: every inline cell button keeps the focus"""),
]
