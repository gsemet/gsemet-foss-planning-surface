F = "src/core/palette/paletteActions.ts"
T = ["page/modules/tocAction.test", "page/modules/slashMenu.test"]
BREAKS = [
    ("074S2-alias", F, 'slash: { aliases: ["toc", "contents", "table of contents", "outline", "summary"] },', 'slash: { aliases: ["toc", "contents", "table of contents"] },', T),
    ("074S2-group", F, '''    group: "block",
    modes: ["strict"],
    scopes: ["block"],
  },
  // @implements_req SwRS-MDOKFSTUDIO-TABLE-015''', '''    group: "insert",
    modes: ["strict"],
    scopes: ["block"],
  },
  // @implements_req SwRS-MDOKFSTUDIO-TABLE-015''', T),
]
