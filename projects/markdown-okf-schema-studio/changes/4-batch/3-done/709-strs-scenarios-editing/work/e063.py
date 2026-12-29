FL = "test/page/runtimeEditorFlush.test.ts"
EDITS = [
    (FL, '  textarea.dispatch("keydown", { key: "b", code: "KeyB", ctrlKey: true, preventDefault: () => { prevented += 1; } });\n  assert.equal(slashMenuOf(harness), undefined);\n',
        '  textarea.dispatch("keydown", { key: "b", code: "KeyB", ctrlKey: true, preventDefault: () => { prevented += 1; } });\n  assert.ok(!slashMenuOf(harness), "the menu is closed");\n'),
]
