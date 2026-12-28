BREAKS = [
    ("009-S5 refresh keeps forcing", "src/session/features/rendering.ts",
     "      preview.edits.forceNextResult = false;\n      ",
     "      ",
     ["host/previewTiming.test.ts"]),
    ("012-S3 cancel restores nothing", "src/session/features/blockEdits.ts",
     "edit.pendingText = edit.blankRunRegion ? edit.blankRunRegion.text : edit.originalText;",
     "edit.pendingText = edit.lastSavedText;",
     ["session/blockReq.requirements.test.ts"]),
]
