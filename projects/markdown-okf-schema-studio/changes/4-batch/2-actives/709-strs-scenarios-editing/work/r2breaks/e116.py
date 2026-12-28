P = "src/core/palette/paletteActions.ts"
M = "src/page/modules/slashMenu.ts"
U = ["page/modules/slashMenu.test.js"]
BREAKS = [
    ("116-s4 hint with the info icon", P, 'hint: "calloutBulb",', 'hint: "calloutInfo",', U),
    ("116-s4 custom without the admonition icon", P, 'icon: ADMONITION_ICONS[option.value],', 'icon: ADMONITION_ICONS[option.value === "custom" ? "note" : option.value],', U),
    ("116-s4 popover offers the version admonitions", P, '  { value: "custom", label: "Custom\\u2026" },\n];', '  ...["versionadded"].map((value) => ({ value, label: value })),\n  { value: "custom", label: "Custom\\u2026" },\n];', U),
    ("116-s5 no preference in the block editor", "src/page/features/blockSourceEditor.ts", 'preferGroup: () => (state.paletteMode === "myst" ? "myst" : state.paletteMode === "full" ? "full" : undefined),', "", ["page/runtimeEditorFlush.test.js"]),
    ("116-s5 roleKbd in gfm", P, 'title: "Keyboard key ({kbd} role)",\n    icon: "kbd",\n    group: "myst",\n    modes: ["myst"],', 'title: "Keyboard key ({kbd} role)",\n    icon: "kbd",\n    group: "myst",\n    modes: ["gfm", "myst"],', ["page/runtimeEditorFlush.test.js"]),
    ("116-s7 gfm alert icons differ", P, 'icon: ADMONITION_ICONS[option.label.toLowerCase()],', 'icon: ADMONITION_ICONS["note"],', ["page/modules/inlineCodeAction.test.js"]),
]
