P = "src/page/modules/inlineEditActions.ts"
A = "src/core/palette/paletteActions.ts"
M = ["page/modules/inlineMarkerRefusals.test.js"]
R = ["page/runtimePaletteActions.test.js"]
BREAKS = [
    ("S10 refusal removed", P, "if (value.charAt(start - 1) === \"`\" || value.charAt(end) === \"`\") return undefined;", "", M),
    ("S5 sub not offered in a cell", A, "icon: \"sub\",\n    group: \"myst\",\n    modes: [\"myst\"],\n    scopes: [\"block\", \"cell\"],", "icon: \"sub\",\n    group: \"myst\",\n    modes: [\"myst\"],\n    scopes: [\"block\"],", R),
    ("S7 kbd not offered in a cell", A, "icon: \"kbd\",\n    group: \"github\",\n    modes: [\"gfm\"],\n    scopes: [\"block\", \"cell\"],", "icon: \"kbd\",\n    group: \"github\",\n    modes: [\"gfm\"],\n    scopes: [\"block\"],", R),
    ("S10 inline code missing in cell", A, "    scopes: [\"block\", \"cell\"],\n    shortcut: { codes: [\"KeyE\"]", "    scopes: [\"block\"],\n    shortcut: { codes: [\"KeyE\"]", R),
    ("S4 strikethrough gets a shortcut", A, "    icon: \"strikethrough\",\n    group: \"inline\",", "    icon: \"strikethrough\",\n    shortcut: { codes: [\"KeyY\"], keys: [\"y\"] },\n    group: \"inline\",", R),
]
