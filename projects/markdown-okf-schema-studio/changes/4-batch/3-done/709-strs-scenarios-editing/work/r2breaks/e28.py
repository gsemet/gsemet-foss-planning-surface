F = "src/page/features/blockSelectionView.ts"
T = ["page/runtimeBlockSelection.test.ts", "page/runtimeBlockSelectionScenarios.test.ts"]
BREAKS = [
    ("notice", F, "selectionNoticeTimer = window.setTimeout(() => announceSelection(selectionElements.length), 4000);", "selectionNoticeTimer = window.setTimeout(() => announceSelection(selectionElements.length), 40000);", T),
    ("reason", F, "if (typeof message.reason === \"string\") showSelectionNotice(message.reason);", "", T),
]
