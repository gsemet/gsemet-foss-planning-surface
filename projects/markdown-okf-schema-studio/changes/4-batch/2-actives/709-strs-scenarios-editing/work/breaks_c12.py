P2 = "src/page/modules/editPalette.ts"
M = "page/modules/editPalette.test"
BREAKS = [
    ("087S6 rows not capped", P2, "grid.rows = Math.min(grid.max.rows, grid.rows + 1);", "grid.rows = grid.rows + 1;", [M]),
    ("087S6 columns not capped", P2, "grid.cols = Math.min(grid.max.cols, grid.cols + 1);", "grid.cols = grid.cols + 1;", [M]),
]
