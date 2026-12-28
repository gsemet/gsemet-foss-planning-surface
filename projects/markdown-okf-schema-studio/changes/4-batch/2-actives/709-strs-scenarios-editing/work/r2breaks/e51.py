W_ = "const write = (): PromiseLike<boolean> => applyWrittenEdits(this.manager.host.documents, source.document, [textEdit], {\n      undoGroup: !edit.cancelRequested && edit.writtenRevision === source.document.revision ? \"join\" : \"start\",\n    });"
BREAKS = [
  ("two-text-edits", "src/session/features/blockEdits.ts", W_,
   "const write = (): PromiseLike<boolean> => { void applyWrittenEdits(this.manager.host.documents, source.document, [], {}); return applyWrittenEdits(this.manager.host.documents, source.document, [textEdit], {\n      undoGroup: !edit.cancelRequested && edit.writtenRevision === source.document.revision ? \"join\" : \"start\",\n    }); };",
   ["session/blankRunHost.test.ts"]),
  ("changed-line-accepted", "src/core/mapping/blockRange.ts",
   "return shownBlankLines(text).some((range) => range.line <= line && line <= range.endLine)\n    ? undefined",
   "return shownBlankLines(text).length === 0 || shownBlankLines(text).some((range) => range.line <= line && line <= range.endLine)\n    ? undefined",
   ["session/blankRunHost.test.ts"]),
  ("data-line-shift", "src/core/render/mystNode.ts", '"data-line": line,', '"data-line": line + 1,', ["session/blankRunHost.test.ts"]),
]
