## Summary

The product requirements are checked, and the requirements site is built, with a development tool, okf-schema. This moves it from 0.21.0 to 0.22.0 before the next release. Users of the extension see no change: nothing in `src/` or in the shipped writing skill calls it.

## Deliverables

| | before | after |
| --- | --- | --- |
| okf-schema | 0.21.0 | 0.22.0 |
| Requirements in force with no test marker (new warning `W006`) | 2 | 0 |

## Changes

- `pyproject.toml` and `uv.lock`: `okf-schema[diagrams]>=0.22.0`; no other package moves.
- Two requirements had tests that did not name them (a diagram cache and the first-block clearance of the preview toolbar). The tests now carry the markers; no test code, requirement statement or scenario changes.
- The requirements log records the move, and `CONTRIBUTING.md` names 0.22 as the okf-schema version that sets the Python floor (still 3.12).

## Impacts

No visual change: a development tool, its lock and test comments. `okfreq validate` looks slower with 0.22.0 on the developer machine (35 to 71 s against 20 to 42 s, three noisy runs each); CI time was not compared.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The repository's copies of the okfreq requirements guideline and agent skills are not refreshed here, although they are older than 0.21.0. That is left to a separate change after the release: the new guideline has writing rules to compare with the project's own, and one skill holds a local section to keep.

## Test plan

- [x] New or changed tests (they fail on the previous code): none, no test code changes, marker comments only
- [x] Requirements: markers in tests, `just requirements-update`, log entry
  - `SwRS-MDOKFSTUDIO-DIAG-047` S1: source `src/core/render/plantUmlRenderer.ts`, test `test/core/render/plantUmlCache.test.ts`
  - `SwRS-MDOKFSTUDIO-PREVIEW-072` S1, S2: source `src/page/modules/firstClearance.ts`, test `test/page/modules/firstClearance.test.ts`
- [x] Changelog: no user-facing change
- [x] Local gates: at 4063424, `just check` passed; `just requirements-chunks` (diagrams drawn) and `just ci-viewer-graph` (60/60) passed on the same change before the commit
- [x] Review: independent review of the diff, approved, committed as 4063424
- [x] CI green: at 4063424, every job that ran passed, `viewer-graph`, the visual jobs and the equality tests included (the real VS Code jobs are skipped on a pull request)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
