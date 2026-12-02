# Conflicts: CR-528 rebase onto 7140d14f (CR-527 rebased)

Rebase of the CR's one commit (14a4e3fa, now 36d2b53f) onto chantier/batch-11/cr-527-a-common-diagram-renderer-and-excalidraw at 7140d14f. No merge commit, no merge, no abort.

## Hunk 1: CHANGELOG.md, top of "Unreleased"
Both sides added a line at the top. Kept both: the base's CR-531 site line first, then this CR's feat line ("A Mermaid diagram, a PlantUML diagram and a chart can be kept in a file ...") with its ending `(CR-528 diagram-align, PR #568, issue #557)` unchanged. Markers removed; the file starts as before (no BOM). Staged with `git add -- CHANGELOG.md`, then `GIT_EDITOR=true git rebase --continue` (message kept). No other file conflicted.

## After the rebase
- `just requirements-update`: "0 indexes updated, 0 requirement OKF projections updated", no diff in the worktree (the W2 broken cross-link warnings in palette-slash SwRS files were already there).
- Fast gate, run in the worktree: `just check`.
  - First run: failed at `security`, `out/test/security/builtPackage.test.js`: "node_modules/cross-spawn is installed in another version than the locked one, '7.0.6' !== '7.1.2'". Cause: the base bumped cross-spawn in the lock file (35b1e0dd) and the worktree's node_modules was older, not a code failure.
  - Ran `fnm exec -- npm ci` in the worktree (no tracked file changed), then `just check` again: exit 0, no failing line (requirements, main paths and use case diagrams checks all pass).
- Working tree clean after the gate.
