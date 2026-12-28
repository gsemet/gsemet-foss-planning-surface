BREAKS = [
  ("cancel-ignored-during-final-save", "src/page/features/blockEditor.ts",
   "rt.detachedSaves.detach(edit);\n      return;", "return;", ["page/runtimeDetachedSaveEnds.test.ts"]),
  ("no-reason-in-reopened", "src/page/features/detachedSave.ts",
   'edit.status.textContent = message.error ?? "";', 'edit.status.textContent = "";', ["page/runtimeDetachedSave.test.ts"]),
  ("frontmatter-error-clears-control", "src/page/features/frontmatterEditor.ts",
   "edit.control.disabled = false;", 'edit.control.disabled = false;\n    edit.control.value = "";', ["page/runtimeFrontmatterSaveEnds.test.ts"]),
  ("unchanged-not-said", "src/session/features/frontmatter.ts",
   "this.postEditSaved(preview, message, true);", "this.postEditSaved(preview, message);", ["session/detachedSave.test.ts"]),
]
