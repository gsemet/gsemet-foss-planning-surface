# Page scan counts (CR-692 blank-run-scans)

Counts, not times. Base `83f57f8f` (the branch of CR-685), against the worktree of round 1.

## Counted test, `test/page/runtimeBlankLinesContainers.test.ts` (C1, C2)

| Case | Counted | Base: 1 group / 6 groups (red) | After: 1 group / 6 groups (green) |
| --- | --- | --- | --- |
| content render, runs in containers | page scans | 38 / 203 | 5 / 5 |
| edit mode turned on, runs in containers | page scans | 14 / 69 | 3 / 3 |
| runs with no block above, no front matter | lookups of `[data-okf-properties]` | 5 / 25 | 2 / 2 |

A group of the first two cases has 6 runs (8 blank lines); of the third, 4 runs (8 blank lines).

## The specification's table, counted again (C3)

Script: `work/count-table.js`. Each run is in a container of its own.

### Before (base 83f57f8f)
| Where the runs are | One placement, 5 runs | One placement, 50 runs | Whole content render, 5 runs | Whole content render, 50 runs |
| --- | --- | --- | --- | --- |
| top level | 1 | 1 | 5 | 5 |
| quote | 6 | 51 | 20 | 155 |
| admonition | 6 | 51 | 20 | 155 |
| list item | 11 | 101 | 35 | 305 |
| between two items | 11 | 101 | 35 | 305 |
| card | 11 | 101 | 35 | 305 |
| list inside an admonition | 16 | 151 | 50 | 455 |

### After
| Where the runs are | One placement, 5 runs | One placement, 50 runs | Whole content render, 5 runs | Whole content render, 50 runs |
| --- | --- | --- | --- | --- |
| top level | 1 | 1 | 5 | 5 |
| quote | 1 | 1 | 5 | 5 |
| admonition | 1 | 1 | 5 | 5 |
| list item | 1 | 1 | 5 | 5 |
| between two items | 1 | 1 | 5 | 5 |
| card | 1 | 1 | 5 | 5 |
| list inside an admonition | 1 | 1 | 5 | 5 |
