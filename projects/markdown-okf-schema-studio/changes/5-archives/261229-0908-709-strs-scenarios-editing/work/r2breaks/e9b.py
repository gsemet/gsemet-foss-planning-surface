BREAKS = [
 ("shift-arrow-in-box", "src/page/features/blockSelectionView.ts", "        if (ownsKeys(target, \"[data-sphinx-preview-block-editor], [data-okf-properties], [data-okf-frontmatter-editor]\", true)) return;\n        const blank", "        const blank", ["page/runtimeBlockSelection.test.ts"]),
 ("host-reply", "src/session/features/sourceEdits.ts", "if (preview.edits.active) return fail(\"Save or cancel the open Markdown edit before changing a thread.\");", "if (preview.edits.active && action !== \"reply\") return fail(\"Save or cancel the open Markdown edit before changing a thread.\");", ["session/reviewReqThreads.requirements.test.ts"]),
 ("plus-no-wait", "src/page/features/blockEditor.ts", "      if (field.plainSavePending) {", "      if (field.plainSavePending && !field.plainSavePending) {", ["page/fmtableReqFrontmatter.requirements.test.ts"]),
]
