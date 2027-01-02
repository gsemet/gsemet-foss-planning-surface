# CR-749 before and after

Before: base f2b88ee. After: pushed head a896079. Both drawn by `test/visual/capture.py`, scenarios `diagrams/v27`
(light) and `v28` (dark), `--workers 1`, then cropped to the two Vega charts by `../compare.py`.

| Theme | Before | After | What it shows |
| --- | --- | --- | --- |
| Light | before-treemap-tree-light.png | after-treemap-tree-light.png | Tree links reach their nodes and cross no label; treemap unchanged |
| Dark | before-treemap-tree-dark.png | after-treemap-tree-dark.png | Same, and the tree labels go from black to the theme's text colour |

Reproduce: `npm run visual:render`, then
`uv run --no-sync --group docs python test/visual/capture.py --scenario diagrams/v27-chart-theme-light-900 --scenario diagrams/v28-chart-theme-dark-900 --workers 1`,
at each of the two commits (the base needs a `node_modules` of its own or a junction to one).
