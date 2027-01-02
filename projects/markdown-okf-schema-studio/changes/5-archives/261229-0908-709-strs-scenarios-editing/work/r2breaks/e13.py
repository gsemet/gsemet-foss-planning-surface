S = "src/session/features/sourceEdits.ts"
B = "src/session/features/blockEdits.ts"
F = "src/page/features/frontmatterEditor.ts"
BREAKS = [
 ("no-own-step", S, "applyWrittenEdits(this.manager.host.documents, document, edits, { ownUndoStep: true })", "applyWrittenEdits(this.manager.host.documents, document, edits)", ["session/reviewReqThreads.requirements.test.ts", "session/renderReq.labelRename.requirements.test.ts"]),
 ("no-render-after-final", B, "const refreshes = edit.hasAppliedEdit\n", "const refreshes = false && edit.hasAppliedEdit\n", ["session/blockReq.requirements.test.ts"]),
 ("cut-reject-hidden", S, "    }).then(undefined, fail);\n", "    }).then(undefined, () => undefined);\n", ["session/blockReq.requirements.test.ts"]),
 ("error-closes-field", F, "    edit.status.textContent = typeof message.error === \"string\"\n", "    closeFrontmatterEditor();\n    edit.status.textContent = typeof message.error === \"string\"\n", ["page/runtimeFrontmatterSaveEnds.test.ts"]),
]
