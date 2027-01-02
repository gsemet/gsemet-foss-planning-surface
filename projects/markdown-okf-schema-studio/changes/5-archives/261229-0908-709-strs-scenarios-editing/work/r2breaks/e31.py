L="src/core/state/editLock.ts"
BREAKS=[
 ("queued-first", "src/session/features/blockEdits.ts", "queued.forEach((work) => work());", "queued.slice(1).forEach((work) => work());", ["session/blockReq.requirements.test.ts","session/editLockReadyRace.test.ts"]),
 ("replaced", "src/session/features/pageDocument.ts", "        target.edits.active = undefined;\n        queuedAfterAssign = target.edits.lock.release();", "        queuedAfterAssign = [];", ["session/detachedSave.test.ts"]),
 ("detached-ready", "src/session/features/rendering.ts", "preview.edits.active.detached === true\n", "preview.edits.active.detached === undefined\n", ["session/detachedSave.test.ts"]),
 ("reopen-render", "src/session/features/detachedEdits.ts", "    if (preview.document && !preview.disposed) {", "    if (preview.document && preview.disposed) {", ["session/detachedSave.test.ts"]),
 ("silent", "src/page/features/blockEditor.ts", "if (edit.reportClose) postEditClosed(edit.editId);", "postEditClosed(edit.editId);", ["page/runtimeBlockEditor.test.ts"]),
 ("timer", L, "    this.awaitingFirstReady = !pageReady;\n", "    this.awaitingFirstReady = !pageReady;\n    (setTimeout(() => this.release(), 60_000) as { unref?: () => void }).unref?.();\n", ["session/editLockReadyRace.test.ts"]),
 ("other-close", L, "(editId !== undefined && editId !== this.pageEditorId)", "(false)", ["host/previewTiming.test.ts"]),
]
