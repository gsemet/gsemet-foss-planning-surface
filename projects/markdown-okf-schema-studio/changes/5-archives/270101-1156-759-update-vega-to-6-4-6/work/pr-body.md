## Summary

Charts were drawn with Vega 6.4.5 and vega-interpreter 2.3.5, one patch release behind the versions that the automated dependency update asked for. This moves them to Vega 6.4.6 and vega-interpreter 2.3.6. Charts look the same.

## Deliverables

| Package | Before | After |
| --- | --- | --- |
| `vega` | 6.4.5 | 6.4.6 |
| `vega-interpreter` | 2.3.5 | 2.3.6 |
| `vega-lite` | 6.5.0 | 6.5.0 (unchanged) |
| Other Vega sub-packages in the lock | one patch behind | 27 packages, one patch each |

## Changes

- `package.json`: the two exact pins.
- `package-lock.json`: updated on the existing lock with `npm install --package-lock-only --before=2026-12-30`. The date matters: Vega 6.5.0 came out on 2026-12-31, and a plain `npm install` would place its sub-packages under Vega 6.4.6, which gives many copies of `vega-util` and draws no chart. The lock holds one copy of each Vega package.
- `CHANGELOG.md`: one line.

## Impacts

No visual change: these are patch releases of the chart library. One difference in the drawn SVG, on a bar chart for instance: the inner groups that had `role="graphics-object"` now have `role="graphics-object group"`, a fallback for screen readers.

## Blast radius

- **2**: several features or shared code; revert is possible but needs checks or follow-ups.

Grade: 2, every chart of the preview and of the HTML export is drawn by these packages; a `git revert` restores the previous versions.

## Test plan

- [x] New or changed tests: none, the existing chart tests pass unchanged (79 tests)
- [x] Requirements: no behaviour change
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` (1 of 1085 release tests failed on a Windows file-lock race unrelated to this change, all other steps passed), `just release-tests` re-run (1085 passed), `just audit`
- [x] Review: approved, committed as 87f2d336f
- [x] CI green: pull request checks, and the real VS Code window jobs (integration, acceptance, performance, stress) run on the branch

🤖 Generated with [Claude Code](https://claude.com/claude-code)
