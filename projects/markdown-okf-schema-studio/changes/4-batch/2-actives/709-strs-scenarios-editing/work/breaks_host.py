BREAKS = [
    ("032-S9 switch keeps the page editor lock", "src/session/previewManager.ts",
     "    session.edits.lock.forgetPage();\n    session.edits.watchedPageEditorId = undefined;\n",
     "    session.edits.watchedPageEditorId = undefined;\n",
     ["host/previewTiming.test.ts"]),
]
