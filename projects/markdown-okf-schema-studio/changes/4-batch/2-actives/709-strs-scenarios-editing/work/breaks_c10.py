S = "src/page/modules/editPalettePopovers.ts"
BREAKS = [
    ("086S4 Ctrl+Enter inserts", S, "if (fromField && event.key === \"Enter\") {\n      swallow();\n      if (event.metaKey || event.ctrlKey) {",
     "if (fromField && event.key === \"Enter\") {\n      swallow();\n      if (event.metaKey && event.ctrlKey) {", ["page/runtimePaletteActions.test"]),
]
