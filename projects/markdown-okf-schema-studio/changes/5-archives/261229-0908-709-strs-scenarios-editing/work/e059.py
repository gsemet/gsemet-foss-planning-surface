FL = "test/page/runtimeEditorFlush.test.ts"
EDITS = [
    (FL, 'test("finishing the editor closes the menu and saves the text as typed", () => {',
        'test("finishing the editor closes the menu and leaves the text as typed", () => {'),
    (FL, '  harness.editModeButton.dispatch("click");\n  assert.ok(!slashMenuOf(harness), "the menu is closed");\n'
         '  assert.equal([...harness.messages].reverse().find((message) => message.type === "previewEditSave")?.editedText, "Intro /ta\\n");\n',
        '  findButton(harness, "Cancel editing and restore the original text").dispatch("click", { preventDefault: () => undefined });\n'
        '  assert.ok(!slashMenuOf(harness), "the menu is closed");\n'
        '  assert.equal(textarea.value, "Intro /ta");\n'),
    (FL, '  cellMarkup,\n', '  cellMarkup,\n  findButton,\n'),
]
