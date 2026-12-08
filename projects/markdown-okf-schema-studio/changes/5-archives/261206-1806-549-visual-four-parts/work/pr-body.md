## Summary

The two visual CI jobs are the critical path of every pull request that touches the visual scope: each spent about 7.5 minutes in `just ci-visual <part>` (run 47632307349 of `main`). The visual campaign now runs in four parts, in four named jobs side by side (`visual`, `visual-2`, `visual-3`, `visual-4`), with the e2e groups spread over the parts by measured duration, so the slowest part shrinks. The aggregate `checks` job keeps its name, so branch protection does not change.

## Deliverables

| Part | Job | Groups | Measured |
| --- | --- | --- | --- |
| 1 | `visual` | rendering-core, code-blocks, gfm, myst (+ breakout tests) | 179 s + 22 s |
| 2 | `visual-2` | diagrams, frontmatter-schema, frontmatter-editing, layout-width | 224 s |
| 3 | `visual-3` | theme-zoom, toolbar-navigation, block-editing | 185 s |
| 4 | `visual-4` | palette-slash, table-editing, review-annotations, lifecycle-sync, trust-security | 241 s |

Figures come from run 47632307349 (the newest green push run of `main` given for the split). Each part is a run of consecutive groups in e2e order.

## Changes

- `test/visual/capture.py`, `merge_parts.py`: four parts; `--part 5` is a usage error.
- `justfile`: `just ci-visual [1|2|3|4]`; no part runs all four then the merge.
- `.github/workflows/ci.yml`: jobs `visual-3`, `visual-4`; `report` and `checks` read five visual results.
- `scripts/select_e2e_run.py`: two more visual artifacts; a heavy run made before this change stops qualifying for Pages.
- Docs, guidelines, SwRS CORE-076 and the tests that name the visual jobs.

## Impacts

Runner time grows by about 3 minutes per run in the visual scope. No user-visible change.

Measured on this branch's two first runs (the pull request run, then a `workflow_dispatch` run):

| Job | PR run | Dispatch run |
| --- | --- | --- |
| `visual` (part 1) | 4m19 | 4m25 |
| `visual-2` | 5m23 | 5m19 |
| `visual-3` | 4m52 | 4m00 |
| `visual-4` | 5m34 | 4m53 |

Capture time per part in the PR run: 156 s, 239 s, 192 s, 247 s (`report` prints four `visual part N: passed` lines). Visual critical path from the start of `visual-scope` to the end of `report`: about 6m20 in the dispatch run (visual-scope 10 s, slowest part 5m19, report 45 s); `checks` then ends when `static-windows` does (about 12m in that run), which this change does not touch, against 476 to 691 s for the last 30 pull requests; the 6-minute target is a measurement, not a pass criterion. No other consecutive split has a slowest part more than 30 s smaller, so the split from run 47632307349 is kept. A heavy run made before this change holds two visual artifacts and no longer qualifies as the source of the Pages reports.

## Blast radius

Grade: 3 (CI). A plain revert restores two parts.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS-MDOKFSTUDIO-CORE-076 updated, markers in tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at ea90f05: `just check` (15 steps), `just requirements-lint`, `just preflight` (static and security stages on Windows)
- [x] Review (inspector approved at 8d44f0b diff, committed as ea90f05)
- [x] CI green at ea90f05 (pull request run and dispatch run)
