S = "src/page/modules/editPalettePopovers.ts"
P2 = "src/page/modules/editPalette.ts"
M = "page/modules/editPalette.test"
R = "page/runtimeEditPalette.test"
BREAKS = [
    ("087S3 grid stays after click", S, "    closePopover();\n    run(action, hit.rows + \"x\" + hit.cols);",
     "    run(action, hit.rows + \"x\" + hit.cols);", [R]),
    ("087S4 first arrow also grows", P2, "if (grid.rows === 0) {\n", "if (grid.rows === -1) {\n", [R]),
    ("087S5 label click chooses 1x1", S, "    const hit = cellOf(event);\n    if (!hit) return;\n    closePopover();",
     "    const hit = cellOf(event) ?? { rows: 1, cols: 1 };\n    if (!hit) return;\n    closePopover();", [M]),
    ("087S6 rows not capped", P2, "grid.rows = Math.min(grid.max.rows, grid.rows + 1);", "grid.rows = grid.rows + 1;", [M]),
    ("087S6 hover off a cell clears", S, "    const hit = cellOf(event);\n    if (!hit) return;\n    state.rows = hit.rows;",
     "    const hit = cellOf(event) ?? { rows: 0, cols: 0 };\n    state.rows = hit.rows;", [M]),
]
