A = "src/core/palette/paletteActions.ts"
S = ["page/modules/slashMenu.test.js"]
BREAKS = [
    ("S1 vega loses its chart alias", A, "aliases: [\"vega\", \"chart\", \"plot\"]", "aliases: [\"vega\", \"plot\"]", S),
    ("S3 uml alias gone", A, "aliases: [\"uml\", \"sequence\"", "aliases: [\"sequence\"", S),
    ("S1 vega button before vega-lite", A, "  vega: {\n    slash: { aliases: [\"vega\", \"chart\", \"plot\"] },\n    label: \"Vega chart\",\n    title: \"Vega chart\",", "  vega: {\n    slash: { aliases: [\"vega\", \"chart\", \"plot\"] },\n    label: \"Vega chart\",\n    title: \"Chart\",", S),
    ("S3 plantuml sample broken", "src/page/modules/blockEditActions.ts", "Alice -> Bob: Hello\\n@enduml", "Alice -> Bob\\n@enduml", ["core/render/mystPaletteRendering.test.js"]),
]
