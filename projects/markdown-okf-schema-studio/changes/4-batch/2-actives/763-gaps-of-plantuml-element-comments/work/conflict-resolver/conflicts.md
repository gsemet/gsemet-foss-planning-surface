# CR-763 rebase of be0129e0f onto origin/main (e4756f3cd, CR-764 merged)

Rebase: done, one commit, head 29e622b48a9842abea8ea465f4999753f080e088, message unchanged, nothing pushed.
Gate: `just --justfile <worktree>/justfile --working-directory <worktree> check` -> pass (exit 0, work/gates/conflict-resolver-check-r3.txt).
open: none

## CHANGELOG.md, `## Unreleased` (the only conflict)

Both sides added lines at the same place. Kept both: the base's lines first (its two CR-764 lines last),
then CR-763's four lines, appended at the end of the list. The blank line before `## 1.19.0` is kept.

## requirements/tiers/log.md (auto-merged, union)

All entries of 2027-01-01 are there: CR-764, CR-761, CR-762, then CR-763. CR-763's 12 added lines are kept.

## Before the gate

The base changed no lock file, so `just dev` was not run again. The tree was clean after the gate.
