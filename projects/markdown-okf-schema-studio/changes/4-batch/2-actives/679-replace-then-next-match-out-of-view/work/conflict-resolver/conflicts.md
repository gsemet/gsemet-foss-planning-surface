# Conflicts, CR-679 (restack onto ca3b8c05)
Rebase: done; 8765e1ed (on e3d70802) replayed onto ca3b8c05 (CR-678) as cd015f9b00b290c0ad335fed755f1d420670470b. Not pushed.
Fast gate: `just check` not run, by the launcher's order (the pull request CI is the gate).
Run at cd015f9b: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed;
`just requirements-ids-check origin/main`: passed (0 ids added, 23 refs compared). Tests: none, the conflict touches no code.
open: none

## CHANGELOG.md, Unreleased
One hunk: the base reworded the CR-678 line; CR-679 added its line above the old wording.
Choice: CR-679's line kept as written, above the base's new CR-678 line; the old CR-678 wording dropped. No BOM, as before.

## requirements/tiers/log.md (auto-merged, merge=union)
Against ca3b8c05 the only change is the CR-679 entry (9 lines, added once) under `## 2026-12-24`, above CR-676.
The base's reworded CR-678 entry is intact; no blank line dropped, no heading duplicated. No BOM.

`git range-diff e3d70802..8765e1ed ca3b8c05..cd015f9b`: only the CR-678 context line of CHANGELOG.md differs.
