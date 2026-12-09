# Conflicts: CR-573 rebase on origin/main (dc6771aa)

Kind: restack by rebase, old head 174f093, new head 0a213580332e47d004f613c42980a796c4a5176b.

## CHANGELOG.md, commit d8351369 (1 hunk, "Unreleased" list)

- HEAD side: the CR-576 line ("Test-only: a guard-rail test ... (CR-576, PR #655)").
- CR-573 side: the Auto width line (linked image breaks out, paragraph of images widens).
- Choice: keep both, one after the other (CR-576 line first, as on main, then the CR-573 line). No text changed.
- The next commit ("reference the pull request") then applied cleanly: the CR-573 line ends "PR #650".
- No BOM before or after. No conflict marker left.

## requirements/tiers/log.md

No conflict. Checked after the rebase: blank line before every `### ` entry, including `### CR-573:` (line 12) and `### CR-576:` (line 21).

## Result

Rebase finished, 3 commits, no merge commit, working tree clean. Not pushed.

## Fast gate

`just check` at 0a213580: passed (all 15 steps passed, total wall time 219.1 s).
