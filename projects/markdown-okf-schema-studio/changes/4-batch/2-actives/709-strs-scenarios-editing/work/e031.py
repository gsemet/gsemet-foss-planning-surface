M = "// @tests_req SwRS-MDOKFSTUDIO-EDIT-"
P = "test/page/modules/editPalette.test.ts"
A = "test/page/modules/editActions.test.ts"
R = "test/page/runtimePaletteActions.test.ts"
EDITS = [
    (P, 'test("T24: the filter matches English names', M + '086#S2\ntest("T24: the filter matches English names'),
    (P, """  assert.equal(headings.filter((e) => e.getAttribute("hidden") === null).length, 1);
  field.value = "  WARN ";
  field.dispatch("input");
  assert.deepEqual(shown(emojis).map((e) => e.textContent), ["\\u26a0\\ufe0f"]);
  field.value = "zzz";
  field.dispatch("input");
  assert.equal(shown(emojis).length, 0);
  field.value = "";
  field.dispatch("input");
  assert.equal(shown(emojis).length, emojis.length);
});
""", """  const openHeadings = (): number => headings.filter((e) => e.getAttribute("hidden") === null).length;
  assert.equal(openHeadings(), 1);
  field.value = "  WARN ";
  field.dispatch("input");
  assert.deepEqual(shown(emojis).map((e) => e.textContent), ["\\u26a0\\ufe0f"]);
  assert.equal(openHeadings(), 1, "only its category heading");
  field.value = "zzz";
  field.dispatch("input");
  assert.equal(shown(emojis).length, 0);
  assert.equal(openHeadings(), 0, "no heading");
  field.value = "down  thumbs";
  field.dispatch("input");
  assert.deepEqual(shown(emojis).map((e) => e.getAttribute("title")), ["thumbs down dislike"], "each word, in any order");
  field.value = "\\u2705";
  field.dispatch("input");
  assert.deepEqual(shown(emojis).map((e) => e.textContent), ["\\u2705"], "the typed character");
  field.value = "";
  field.dispatch("input");
  assert.equal(shown(emojis).length, emojis.length);
  assert.equal(openHeadings(), headings.length, "every heading");
});
"""),
    (P, 'test("T24: Enter in the filter inserts the first match', M + '086#S4\ntest("T24: Enter in the filter inserts the first match'),
    (P, """  assert.equal(popover(h.root), undefined);

  const again = openEmoji(h);
  const before""", """  assert.equal(popover(h.root), undefined);

  const shifted = openEmoji(h);
  shifted.field.value = "check mark button";
  shifted.field.dispatch("input");
  shifted.field.dispatch("keydown", { key: "Enter", shiftKey: true, preventDefault: () => undefined });
  assert.equal(h.textbox.value, "\\u2705\\u2705");
  assert.ok(popover(h.root), "Shift keeps the picker open");
  button(h.root, "emoji").dispatch("click", click);

  const again = openEmoji(h);
  const before"""),
    (P, 'test("T24: arrow keys move through the visible emoji', M + '086#S4\ntest("T24: arrow keys move through the visible emoji'),
    (P, """  emojis[0].dispatch("keydown", { key: "ArrowUp", preventDefault: () => undefined });
  assert.equal(focused.at(-1), field);
});
""", """  emojis[0].dispatch("keydown", { key: "ArrowUp", preventDefault: () => undefined });
  assert.equal(focused.at(-1), field);
  emojis[3].dispatch("keydown", { key: "ArrowUp", preventDefault: () => undefined });
  assert.equal(focused.at(-1), field, "from any button of the first row");
  emojis[9].dispatch("keydown", { key: "ArrowUp", preventDefault: () => undefined });
  assert.equal(focused.at(-1), emojis[1], "eight back");
  emojis[9].dispatch("keydown", { key: "ArrowLeft", preventDefault: () => undefined });
  assert.equal(focused.at(-1), emojis[8]);

  // Only the emoji the filter leaves are walked.
  field.value = "thumbs";
  field.dispatch("input");
  const [up, down] = shown(emojis);
  field.dispatch("keydown", { key: "ArrowDown", preventDefault: () => undefined });
  assert.equal(focused.at(-1), up);
  up!.dispatch("keydown", { key: "ArrowRight", preventDefault: () => undefined });
  assert.equal(focused.at(-1), down);
  down!.dispatch("keydown", { key: "ArrowLeft", preventDefault: () => undefined });
  assert.equal(focused.at(-1), up);
});
"""),
    (A, 'test("emoji refuses anything that is not', M + '086#S6\ntest("emoji refuses anything that is not'),
    (A, 'for (const arg of [undefined, "", "a", "<b>", "\\n", "\\u2705x", "x".repeat(20)]) {',
        'for (const arg of [undefined, "", "a", "abc", "<b>", "\\n", "\\u2705x", "x".repeat(20)]) {'),
    (R, """// T35: the inline palette group merged into the table cell bar.""", M + """086#S4
test("Ctrl or Cmd with Enter in the emoji filter closes the picker and finishes the edit", () => {
  for (const modifier of [{ ctrlKey: true }, { metaKey: true }]) {
    const harness = createRuntimeHarness();
    const textarea = openBlockEditorWithSource(harness);
    stubExecCommand(harness, textarea);
    textarea.value = "typed text";
    textarea.dispatch("input");
    paletteButton(harness, "emoji").dispatch("click", { preventDefault: () => undefined });
    const field = allDescendants(paletteMenu(harness)!).find((e) => e.getAttribute("data-emoji-filter") !== null)!;
    field.dispatch("keydown", { key: "Enter", ...modifier, preventDefault: () => undefined, stopPropagation: () => undefined });
    assert.equal(paletteMenu(harness), undefined, "the picker is closed");
    assert.equal(textarea.value, "typed text", "no emoji is inserted");
    assert.equal(harness.mappings[1].getAttribute("data-sphinx-preview-editing"), null, "the editor is closed");
    const last = harness.messages.filter((message) => message.type === "previewEditSave").at(-1);
    assert.equal(last?.final, true, "the edit is finished");
  }
});

// T35: the inline palette group merged into the table cell bar."""),
]
