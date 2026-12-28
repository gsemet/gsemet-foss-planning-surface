BSE = "src/page/features/blockSourceEditor.ts"
BREAKS = [
    ("112S4 beyond goes to start", BSE, "const from = Math.min(start, length);\n          const to",
     "const from = start > length ? 0 : start;\n          const to", ["page/paletteReq.requirements.test"]),
]
