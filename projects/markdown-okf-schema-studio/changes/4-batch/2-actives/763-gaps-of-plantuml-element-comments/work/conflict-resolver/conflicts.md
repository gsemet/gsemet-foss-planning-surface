# CR-763 rebase of 72cb84195 onto CR-762 (fe1e83b4c)

Rebase: done, one commit, head aacc4ba0e9e2edf625dfc9199509c0a81b3d9297, message unchanged, nothing pushed.
Gate: `just --justfile <worktree>/justfile --working-directory <worktree> check` -> pass (exit 0, work/gates/conflict-resolver-check-r2.txt).
open: none
Note: origin/main now has the same tree as fe1e83b4c under other SHAs (25884c7ae is its tip): CR-762 looks merged.

## CHANGELOG.md, `## Unreleased` (the only conflict)

Both sides added lines at the same place. Kept both: the base's four lines (CR-759, CR-758, two of CR-762)
first, then CR-763's four lines, appended at the end of the list as the release process asks.
The blank line before `## 1.19.0` is kept.

## requirements/tiers/log.md (auto-merged, union)

Both entries of 2027-01-01 are there (CR-762, then CR-763), after CR-761's. `scripts/requirements_log.py`
added one blank line between the CR-762 and CR-763 entries; it is part of the rebased commit.

## Before the gate

The base changed `package-lock.json` and `uv.lock`, so `just dev` was run first (exit 0,
work/gates/conflict-resolver-just-dev-r2.txt). No lock file was edited; the tree was clean after it.
