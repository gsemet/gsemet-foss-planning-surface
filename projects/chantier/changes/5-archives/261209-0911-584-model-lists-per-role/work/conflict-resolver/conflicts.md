# Conflicts: CR-584 restack onto CR-588 (ab5e3ca)

Rebase: `git rebase --onto chantier/batch-34/cr-588-let-ci-be-the-pre-push-gate-with-a-windo a5e0e2a` from d09f50a.
The CR-585/CR-587 commits (1e181b2f, c68ea050, 7fc12a6d) were skipped as already applied; two CR-584 commits replayed.
New head: c607c3f8 (13b28b1e feat, c607c3f8 test). Not pushed.

## skills/chantier/scripts/cli/tests/test_help_topics.py (commit 6f99a2b3)

One hunk in `_FIGURES` (the help-topic byte figures), lines for retake-stack ... stack-joins:
- base (CR-588 side) raised `cr-ship` 3388 -> 3565;
- CR-584 raised `cr-workers` 3252 -> 3347 and `stack-restack` 3551 -> 3605.

Choice: keep both, per figure: `cr-workers=3347`, `cr-ship=3565`, `stack-restack=3605`.
`test_help_topics.py` passes (22 passed) with the merged figures. No BOM added (file unchanged at its start).

## Fast gate

`just check-changed chantier/batch-34/cr-588-let-ci-be-the-pre-push-gate-with-a-windo` at c607c3f8:
passed (1364 passed, 1 skipped in 162.39s; release-notes check ok). No failing lines.
