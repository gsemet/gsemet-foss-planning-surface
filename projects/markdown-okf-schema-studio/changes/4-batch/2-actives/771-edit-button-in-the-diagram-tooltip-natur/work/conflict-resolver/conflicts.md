# CR-771 rebase onto origin/main 09acf15cf

Result: rebased, 2/2 commits; head 89543675f95741aad63e1da1fb3511e0d07f4ff5; worktree clean; not pushed.
Gate: `just check` pass (exit 0, total 1023.9 s; output in work/gates/resolver-check-89543675f.txt)
open: none

## CHANGELOG.md, Unreleased (commit 3d33fd58e, now cc04bb8ce)

Both sides added a first line: kept both, the CR-771 `feat` above the CR-768 `fix` of origin/main.

## requirements/tiers/log.md (auto-merged, `merge=union`)

The union merge left no blank line between the CR-768 entry and the CR-771 `###` heading under
`## 2027-01-02`: added one, in the first commit. One date heading, both entries whole, and the line
of the second commit sits under CR-771. `scripts/requirements_log.py` after the rebase: unchanged.
