R = "src/core/palette/paletteActions.ts"
I = "src/page/modules/inlineEditActions.ts"
BREAKS = [
    ("123-s3 todo action does not unwrap", I, "return toggleLineComments(ctx, TODO_OPEN, TODO_LINE);", "return toggleLineComments(ctx, TODO_OPEN, /(?!)/u);", ["page/modules/editActions.test.js"]),
    ("123-s4 comment listed", R, '''    modes: ["strict"],
    scopes: ["block"],
    shortcutOnly: true,
    shortcut: { codes: ["Slash"]''', '''    modes: ["strict"],
    scopes: ["block"],
    shortcut: { codes: ["Slash"]''', ["page/modules/slashMenu.test.js"]),
]
