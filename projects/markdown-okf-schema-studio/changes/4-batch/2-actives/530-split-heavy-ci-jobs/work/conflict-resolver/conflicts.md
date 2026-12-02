# Conflicts: CR-530 rebased onto origin/main (54022def)

Rebase of `chantier/batch-11/cr-530-the-heavy-ci-finishes-faster-integration` onto origin/main 54022def. The 7 commits of CR-529 were skipped as already applied; the one CR-530 commit (ca022902) became 0efe2ffd. No merge commit in the branch.

## requirements/tiers/log.md (UU), one hunk

Both sides added a section under `## 2026-12-02`: origin/main the draw.io entry (CR-535), CR-530 the entry "The heavy CI runs integration and stress in two parts". Both entries kept whole, main's first, then CR-530's, a blank line between, markers removed. The file starts as before (`# U`, no BOM). No generated block was touched, so `just requirements-update` was not rerun.

## Auto-merged files checked for coherence

- justfile: `ci-integration PART=""`, `ci-stress REPEAT SHARD`, the `ci-report` merge step and the `release-tests` list of CR-530 sit on main's justfile with no overlap.
- CONTRIBUTING.md: the CR-530 sentences (parts, shards, release check, re-run) read coherently on main's text.

## Fast gate

The project's rules name `just check` (change-requests-lifecycle.guidelines.md, "Rebase on the base, then run the project's fast gate (`just check`)"). Run at the rebased head 0efe2ffd as `just check` in the worktree: exit 0, no failing line. The output holds only requirements-lint `W2 ... Broken cross-link` warnings on existing SwRS files (PALETTE-109, 153, 203, 217, 264), not failures.
