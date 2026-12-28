F = "src/page/features/blockEditor.ts"
T = ["page/blockReq.requirements.test.ts"]
BREAKS = [
 ("no-restart", F, "    if (edit.autosaveTimer !== undefined) window.clearTimeout(edit.autosaveTimer);\n    edit.autosaveTimer = window.setTimeout", "    edit.autosaveTimer = window.setTimeout", T),
 ("unchanged-posted", F, "if (!final && editedText === edit.lastPostedText) return;", "", T),
]
