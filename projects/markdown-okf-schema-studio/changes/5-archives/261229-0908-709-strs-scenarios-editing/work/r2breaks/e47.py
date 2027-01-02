B = "src/page/features/blockEditor.ts"
BREAKS = [
  ("containers-delete", B, 'if (target.tagName !== "LI") return false;', 'if (target.tagName !== "LI") return true;', ["page/runtimeBlockDelete.test.ts"]),
  ("escape-silent", B, "closeBlockEdit(edit.hasAutosavedChange === true);\n  }\n\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-008", "closeBlockEdit(false);\n  }\n\n  // @implements_req SwRS-MDOKFSTUDIO-EDIT-008", ["page/runtimeBlockDelete.test.ts"]),
  ("stale-lines", "src/core/edits/sourceEdits.ts", "|| restoredLines.start(line - 1) !== sourceStartOffset) return undefined;", ") return undefined;", ["core/edits/blocksDelete.test.ts"]),
  ("alerts-lf-only", "src/core/render/mystGithubAlerts.ts", "const lines = text.split(/\\r\\n|\\r|\\n/u);\n  const output", "const lines = text.split(/\\r?\\n/u);\n  const output", ["session/emptiedBlockDelete.test.ts"]),
]
