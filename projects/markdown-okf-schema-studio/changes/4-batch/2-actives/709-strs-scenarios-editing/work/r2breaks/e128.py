T = ["page/modules/slashSyntaxCoverage.test.js"]
P = "src/core/palette/paletteActions.ts"
BREAKS = [
    ("S1 key entry writes another role", "src/page/modules/editActions.ts",
     "roleKbd: { apply: insertKbdRole },", "roleKbd: { apply: () => undefined },", T),
    ("S1 code-block entry loses its mode", P,
     "icon: \"codeBlock\",\n    group: \"myst\",\n    modes: [\"myst\"],", "icon: \"codeBlock\",\n    group: \"myst\",\n    modes: [\"full\"],", T),
]
