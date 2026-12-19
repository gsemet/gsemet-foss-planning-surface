# Conflicts, CR-638 rebase on origin/main (56fb1560)

- Rebase: done, 2 commits on 56fb1560 (051eda63, 31f97b2d); the tree has one uncommitted fix (below).
- Fast gate, as run: `just check` in the worktree, once at the rebased head (before the log fix): FAILED (release-tests, requirements-lint); all other steps passed (unit 1181 s).
- Failing lines: `requirements-log: line 16: a heading needs exactly one blank line before it` (requirements-lint; test_requirements_log.py, 2 tests of release-tests).
- Cause: both sides appended a `###` entry at the end of the same section of requirements/tiers/log.md; git merged them without a blank line between.
- Fix, uncommitted: one blank line before `### A thread on a whole code block is highlighted...` in requirements/tiers/log.md. Re-run after it: `just requirements-lint` passes, test/build/test_requirements_log.py 9 passed. The full `just check` was not re-run.
- Needs: the steering session or the coder commits requirements/tiers/log.md (I do not commit).
- open: none

## CHANGELOG.md (conflicted, resolved)

Both sides added a line under `## Unreleased`: main's updated `feat:` GFM line (CR-639: glued-tilde and version-number wording) and this CR's `fix:` line (code block thread) plus the older text of the same `feat:` line, which the CR's commit had carried from before main's update.
Choice: kept this CR's `fix:` line first, then main's (newer) `feat:` GFM line; dropped the stale older copy of the `feat:` line, since main's supersedes it. No BOM, line endings unchanged.

## requirements/tiers/log.md (merged without conflict, then fixed)

Both entries kept; see the blank-line fix above.
