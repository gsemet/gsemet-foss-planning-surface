# CR-708 rebase onto CR-707 (ffbc3e8d): done, 5d1c302a -> 8377d70b, 5 commits, messages and authors identical, not pushed
gate: `npx tsc --noEmit`: exit 0; `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed at each of the 5 commits
not run (ordered): `just check`, tests. The adapted preview walks have never run. No conflict markers; no duplicate log, CHANGELOG or test:breakout entry.
open: none

## 9a790ba9 (was 9ddaf848) test: walk every preview use case
- `.github/workflows/ci.yml` matrix: union of both lists, in the order of `test/shared/e2eGroups.ts`.
- `ci.yml` limits, this commit only: diagrams keeps 12/7 (CR-707); the others take CR-708's ceilings 30/20 until measured (final values below).
- `docs/how-we-test.md`, `requirements/guidelines/project.guidelines.md`: both sides' groups and sentences.
- `package.json` test:breakout: CR-707's list plus CR-708's four page tests (stickyBand, themeHosts, tocColumn, toolbarPlace).
- `test/visual/scenarioDefinitions2.ts`: CR-707 removed the GFM-003#S1 marker, CR-708 added PREVIEW-016#S3: only the latter stays.
- `test/walks/vscodeWindow.ts`: both new methods kept (`deleteText`, `undo`).
- `test/walks/bench.ts`: CR-707's shared bench, plus from CR-708: `WalkSetup.settings`, `answerSaveDialog`, `reopen(file?)`. `documentChanges()` now counts for the document shown.
- Duplicate CR-708 helpers dropped, `test/walks/preview.test.ts` adapted: `setSetting` -> `changeSettings`; `deleteTyped` -> `replaceInEditor(UNRENDERABLE, "")`; `host.edits` -> `documentChanges()`; in-place `reopen` -> the returned walk (`again.page`), PREVIEW-005, 008, 009, 010.
- `requirements/tiers/log.md` (auto-merged, not a conflict): restored the lost blank line before the CR-708 heading; the check failed without it.

## 8377d70b (was 5d1c302a) ci: stop a hung acceptance run sooner
- `ci.yml`: job `diagrams && 12 || 5`, test step `diagrams && 7 || 4`; comment cites both runs. The 13 shards have not run together.
- `.agents/guidelines/ci.guidelines.md`: states those limits.
- `CONTRIBUTING.md`: 4 min and `diagrams` 7; CR-707's deadline sentence, with CR-708's 3-minute step budget case added.
