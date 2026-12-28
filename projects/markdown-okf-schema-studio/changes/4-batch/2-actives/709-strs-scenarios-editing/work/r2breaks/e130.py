B = "src/page/modules/blockEditActions.ts"
A = "src/core/palette/paletteActions.ts"
E = ["page/modules/editActions.test.js"]
BREAKS = [
    ("S2 * and + not counted as present", B, ": /^[-*+][ \\t]+/u;\n  const other", ": /^-[ \\t]+/u;\n  const other", E),
    ("S2 numbered toggle off keeps markers on blank case", B, "const filled = lines.filter((line) => line.trim() !== \"\");\n  const remove = filled.length > 0 && filled.every((line) => own.test(line));\n  let number", "const filled = lines;\n  const remove = filled.length > 0 && filled.every((line) => own.test(line));\n  let number", E),
    ("S3 lists offered in a cell", A, "icon: \"bulletList\",\n    group: \"block\",\n    modes: [\"strict\"],\n    scopes: [\"block\"],", "icon: \"bulletList\",\n    group: \"block\",\n    modes: [\"strict\"],\n    scopes: [\"block\", \"cell\"],", ["page/modules/inlineCodeAction.test.js"]),
    ("S2 bullet alias missing", A, "aliases: [\"bullet\", \"bullets\"", "aliases: [\"bulleted\", \"bullets\"", ["page/modules/slashMenu.test.js"]),
    ("S4 checkbox removal keeps the box", B, "if (remove) {\n      const marker = marked![1];", "if (remove && line === \"x\") {\n      const marker = marked![1];", E + ["page/runtimeEditPaletteLines.test.js"]),
]
