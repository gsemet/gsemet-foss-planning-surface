BREAKS = [
    ("S1 no shift", "src/core/state/blockRange.ts", "shift += change.text.length - change.rangeLength;", "shift += 0;",
     ["session/outsideChange.test.js", "core/state/blockRange.test.js"]),
    ("S1 change after conflicts", "src/core/state/blockRange.ts", "} else if (change.rangeOffset < end) {", "} else if (change.rangeOffset <= end + 4) {",
     ["session/outsideChange.test.js", "core/state/blockRange.test.js"]),
    ("S2 conflict silent", "src/session/features/blockEdits.ts",
     "\"The source block changed outside the preview while it was being edited. Copy your text, then reopen the block.\");\n      this.releaseHostEditKeepingEditor(preview);",
     "\"The source block changed outside the preview while it was being edited. Copy your text, then reopen the block.\");",
     ["session/outsideChange.test.js"]),
    ("S2 page drops the typed text", "src/page/features/blockSourceEditor.ts", "edit.hintReplaced = Boolean(edit.textarea);", "edit.hintReplaced = Boolean(edit.textarea);\n      if (edit.textarea) edit.textarea.value = \"\";", ["page/blockReq.requirements.test.js"]),
]
