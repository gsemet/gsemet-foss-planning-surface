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

Runner time grows by about 3 minutes per run in the visual scope; the critical path is expected near 6 minutes (measured figures to be added from the CI runs). No user-visible change.

## Blast radius

Grade: 3 (CI). A plain revert restores two parts.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: No user-facing change
- [ ] Local gates: `just check` (15 steps), `just requirements-lint`
- [ ] Review
- [ ] CI green
