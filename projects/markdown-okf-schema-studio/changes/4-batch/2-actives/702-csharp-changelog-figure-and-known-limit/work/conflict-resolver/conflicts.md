# CR-702 restack: c0fa161b onto origin/main 17f10de5
result: rebase done, new head b9cc9896 (one commit, tree clean), not pushed; 4 files, +5 -3 against origin/main
gate: the project's fast gate `just check` was NOT run, on the launch order (the pull request CI is the gate)
checks: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md` -> requirements-log: passed (exit 0)
checks: `just requirements-ids-check origin/main` -> check-requirement-ids: passed, 0 ids added, 24 refs compared (exit 0)
open: none

## CHANGELOG.md, `## Unreleased` (the only conflict)
- Ours (main): new perf/fix lines CR-692, CR-688, CR-687, CR-686, CR-685 above the CR-684 line, which main left as it was.
- Theirs (c0fa161b): the CR-684 line reworded.
- Choice: every main line kept, in main's order; the old CR-684 line replaced in place by the CR's wording. No line added by the CR (`git diff HEAD --numstat` before continuing: 1 1).
- BOM: none before, none after. No conflict markers left.

## Merged without conflict, checked
- requirements/tiers/log.md: one bullet replaced in place against main; no dropped blank line, no duplicated or damaged entry in the diff.
- SwRS-MDOKFSTUDIO-GFM-007.md: one "Known issue" bullet added; src/core/render/highlight.ts: comment lines only.
- `git grep` for "second and a half" and "the known issue on C# is removed" in CHANGELOG.md, requirements/, src/: nothing.
