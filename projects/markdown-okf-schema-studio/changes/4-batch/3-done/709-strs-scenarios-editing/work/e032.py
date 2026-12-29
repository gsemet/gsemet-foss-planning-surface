EDITS = [
    ("test/page/runtimePaletteActions.test.ts", """    assert.equal(harness.mappings[1].getAttribute("data-sphinx-preview-editing"), null, "the editor is closed");
    const last = harness.messages.filter((message) => message.type === "previewEditSave").at(-1);
    assert.equal(last?.final, true, "the edit is finished");
""", """    const saves = harness.messages.filter((message) => message.type === "previewEditSave" && message.final === true);
    assert.equal(saves.length, 1, "the edit is finished");
"""),
]
