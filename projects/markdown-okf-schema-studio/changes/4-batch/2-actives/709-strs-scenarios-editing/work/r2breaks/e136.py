BREAKS = [
    ("S1 resize placed at once", "src/page/features/listItemMove.ts",
     "window.addEventListener(\"resize\", schedulePosition,", "window.addEventListener(\"resize\", position,",
     ["page/runtimeListItemMove.test.js"]),
    ("S1 no placement after a new render", "src/page/features/listItemMove.ts",
     "schedulePosition();\n      const content",
     "if (!(window as any).okfPlaced) { (window as any).okfPlaced = true; schedulePosition(); }\n      const content",
     ["page/runtimeListItemMove.test.js"]),
    ("S1 column is the list", "src/page/features/listItemMove.ts", "column = at;", "",
     ["page/runtimeListItemMove.test.js"]),
]
