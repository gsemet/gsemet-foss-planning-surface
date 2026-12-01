# Conflicts: CR-527 rebase on origin/main (abd7bc9c)

Old head d5c211ce, new head 4de5d753 (3 commits: e3a6cec5, 536fb56b, 4de5d753). Conflicts at commit 2/3 (08518b9c); commit 3/3 applied clean.

## CHANGELOG.md, "Unreleased"
Both sides added a first bullet (CR-531 site line from main; CR-527 Excalidraw line from the CR). Choice: keep both, main's CR-531 line first, then the CR-527 line, then the existing CR-526 line.

## requirements/tiers/log.md, "2026-12-01"
Both sides added an entry at the same place (CR-531 section from main; CR-527 section from the CR). Choice: keep both whole, CR-531 first, a blank line, then CR-527, then the CR-526 entry.

No BOM in either file before or after. No generated block was in conflict; `just requirements-update` after the rebase: 0 indexes and 0 projections updated, tree stays clean.

## Fast gate
`just check-no-merge-commits`: passed (3 commits since origin/main, no merge commit).
`just check` (full, run in the worktree after the rebase): exit 0; only W2 broken-cross-link warnings of existing palette-slash SwRS, no failure.
