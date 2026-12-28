BREAKS=[
 ("paste-clears", "src/page/features/blockSelectionView.ts", 'else if (message.op !== "delete" && message.op !== "delete-blank-lines") clearBlockSelection();', 'else if (message.op === "cut") clearBlockSelection();', ["page/runtimeBlockSelection.test.ts"]),
 ("take-pin", "src/session/features/scrollSync.ts", "return { line: pin.line, viewportTop: pin.viewportTop };", "return { line: pin.line, viewportTop: pin.viewportTop - 1 };", ["session/blockReq.requirements.test.ts"]),
 ("page-pin", "src/page/features/scrollCore.ts", "Math.min(maxScrollTop(), pinEntry.top - pin.viewportTop)", "Math.min(maxScrollTop(), pinEntry.top)", ["page/runtimeScroll.test.ts"]),
]
