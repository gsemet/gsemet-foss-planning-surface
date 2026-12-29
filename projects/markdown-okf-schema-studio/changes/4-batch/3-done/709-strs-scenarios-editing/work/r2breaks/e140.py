T = ["page/editHandlesNearViewportInChromium.test.js"]
BREAKS = [
    ("140#S1 table handles stay", "src/page/features/tableRowMove.ts", "const rowHandles = state.editMode && movableRows(table);",
     "const rowHandles = movableRows(table);", T),
    ("140#S1 list handles stay", "src/page/features/listItemMove.ts", "const lists = !state.editMode ? [] : scope",
     "const lists = !state.editMode && built.size > 0 ? Array.from(built.keys()) : scope", T),
]
