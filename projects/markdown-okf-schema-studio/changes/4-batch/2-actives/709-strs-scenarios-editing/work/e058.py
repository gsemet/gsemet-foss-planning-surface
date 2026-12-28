F = "test/page/modules/slashMenu.test.ts"
FL = "test/page/runtimeEditorFlush.test.ts"
EDITS = [
    (F, '    if (["ref", "cite", "doc"].includes(id)) assert.ok(popover(viaMenu)[0], alias + " opens its list");\n'
        '    if (["image", "figure"].includes(id)) assert.equal(viaMenu.hostPicks.length, 1, alias + " opens its dialog");\n',
        '    if (["ref", "cite"].includes(id)) assert.ok(popover(viaMenu)[0], alias + " opens its list");\n'
        '    if (["image", "figure", "doc"].includes(id)) assert.equal(viaMenu.hostPicks.length, 1, alias + " opens its dialog");\n'),
    (FL, '  findButton(harness, "Done editing").dispatch("click", { preventDefault: () => undefined });\n',
        '  harness.editModeButton.dispatch("click");\n'),
    (FL, '  findButton,\n', ''),
]
