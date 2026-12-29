T = ["page/blockReq.requirements.test.ts"]
F = "src/page/features/blockSourceEditor.ts"
E = "src/page/features/blockEditor.ts"
BREAKS = [
 ("escape-cancels-composing", F, "if (event.key === \"Escape\" && !event.isComposing) {", "if (event.key === \"Escape\") {", T),
 ("cancel-never-posted", E, "closeBlockEdit(edit.hasAutosavedChange === true);", "closeBlockEdit(false);", T),
 ("cancel-always-posted", E, "closeBlockEdit(edit.hasAutosavedChange === true);", "closeBlockEdit(true);", T),
]
