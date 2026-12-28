M = "src/page/modules/slashMenu.ts"
U = ["page/modules/slashMenu.test.js"]
R = ["page/runtimeEditorFlush.test.js"]
C = ["core/paste/paletteReq.requirements.test.js"]
BREAKS = [
    ("117-s1 exact label as exact alias", M, "let best = scoreText(entry.label, wanted) + 10;", "let best = scoreText(entry.label, wanted);", U),
    ("117-s1 contained below subsequence", M, "return 500 - Math.min(60, at);", "return 200 - Math.min(60, at);", U),
    ("117-s1 ties reversed", M, "right.score - left.score || left.order - right.order", "right.score - left.score || right.order - left.order", U),
    ("117-s3 exact bonus 11", M, "best += best >= 1000 ? 5 : 8;", "best += best >= 1000 ? 11 : 8;", U),
    ("117-s3 lower bonus 5", M, "best += best >= 1000 ? 5 : 8;", "best += 5;", U),
    ("117-s3 lower bonus 10", M, "best += best >= 1000 ? 5 : 8;", "best += best >= 1000 ? 5 : 10;", U),
    ("117-s3 bonus from two letters", M, "wanted.length >= 3) {", "wanted.length >= 2) {", U),
    ("117-s3 cell editor without preference", "src/page/features/tableCellEditor.ts", '        preferGroup: () => (state.paletteMode === "myst" ? "myst" : state.paletteMode === "full" ? "full" : undefined),\n', "", R),
    ("117-s5 tab applies a loose match", M, "if (event.shiftKey || shown.length === 0 || (weak && !moved)) {", 'if (event.shiftKey || shown.length === 0 || (weak && !moved && key === "Enter")) {', U),
    ("117-s5 shift enter applies", M, "if (event.shiftKey || shown.length === 0 ||", "if (shown.length === 0 ||", U),
    ("119-s3 singular", M, '(shown.length === 1 ? " command" : " commands")', '" commands"', U),
    ("119-s3 no command not announced", M, '? "No command"\n      : shown.length', '? ""\n      : shown.length', U),
    ("119-s5 theme colour lost", "src/core/preview/styles/editPaletteStyles.ts", '.sphinx-preview-slash-option[data-active="true"] {\n  background: var(--studio-list-activeSelectionBackground, rgba(128, 128, 128, 0.3));', '.sphinx-preview-slash-option[data-active="true"] {\n  background: rgba(128, 128, 128, 0.3);', C),
]
