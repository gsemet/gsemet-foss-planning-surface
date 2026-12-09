# Conflicts: CR-594 rebased onto origin/main

Rebase of d8fba39 onto origin/main b63f9bf (fetched 2026-12-09); new head ca0cf1f.

## Hunks

1. `skills/chantier/references/topics/cr-ship.md`, the "Then `rebase`" and "Before the first push" bullets.
   - main: added "that the next bullet leaves" to the checks clause and the "Exception: rules that make the PR's CI the pre-push gate ..." sentence.
   - CR: added the `$CHANTIER phase <cr> rebase --lease <n>` first clause (`chain base:` replaces the base `take` printed, for the rebase and the PR), spec part 6.
   - Choice: both. The CR's phase-rebase clause kept whole, plus main's "that the next bullet leaves" and main's Exception sentence.

2. `skills/chantier/references/topics/stack-restack.md`, the "Who moves a branch" bullet.
   - main: the conflict-resolver "is started as the `=== start` block of `$CHANTIER brief conflict-resolver ...` says and gets the output above it".
   - CR: added the `[foreman→driver <cr>]` line clause (pass on to the steering session, `host driver-messages-steering-direct`).
   - Choice: both. The CR's foreman→driver clause plus main's `=== start` block wording.

3. `skills/chantier/scripts/cli/tests/test_help_topics.py`, `_FIGURES` lines for retake..stack-joins.
   - Choice: each figure re-measured after the merge (`help <topic> --host claude`, LF bytes, worktree code): retake=7309, retake-stack=2183 (the CR's), cr-workers=3347 (main's; the CR's 3252 was below main's text), cr-ship=3705 and stack-restack=3778 (new, both sides' text). Other figures on those lines unchanged.

## Fast gate

`just check-changed origin/main`: pass (ruff format/check, mypy, uv lock --check, biome, 31 of 216 test files: 494 passed, 1 skipped in 86.21s; release-notes check ok).
