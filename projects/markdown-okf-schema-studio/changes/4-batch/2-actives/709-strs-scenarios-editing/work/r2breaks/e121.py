R = "src/core/palette/paletteActions.ts"
M = "src/page/modules/slashMenu.ts"
P = "src/page/modules/editPalette.ts"
U = ["page/modules/slashMenu.test.js"]
BREAKS = [
    ("121-s2 bold alias", R, 'slash: { aliases: ["strong", "b"] },', 'slash: { aliases: ["strong"] },', U),
    ("121-s2 key alias", R, 'slash: { aliases: ["kbd", "key", "keyboard", "shortcut"] },', 'slash: { aliases: ["kbd", "key", "keyboard"] },', U),
    ("121-s1 hyperlink", R, 'slash: { aliases: ["url", "hyperlink"] },', 'slash: { aliases: ["url"] },', U),
    ("121-s2 pipe alias", R, 'slash: { aliases: ["pipe", "table", "convert"] },', 'slash: { aliases: ["pipe", "table"] },', U),
    ("121-s2 alert variant alias", R, 'aliases: [option.label.toLowerCase(), "callout", "github"],', 'aliases: [option.label.toLowerCase(), "callout"],', U),
    ("121-s2 aliases never match", M, "for (const alias of entry.aliases)", "for (const alias of [] as string[])", U),
]
