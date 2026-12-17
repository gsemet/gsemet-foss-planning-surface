# Conflicts, CR-632 rebase on origin/main

- rebase: done, head c1ae9032, 2 commits remain on origin/main (the third, 031f9f8, became empty once #735 was in the first), clean tree, no merge commit
- gate: `just check` at the rebased head: passed (all 17 steps, 1135 s)
- open: none

## CHANGELOG.md, commit 1 (953437e3), Unreleased

Both sides added a first line: main's CFM docs line and the CR's edit-cost fix line. Kept both (docs line first, then the fix line); the fix line cites PR #735 (it said #733).

## CHANGELOG.md, commit 3 (031f9f8), Unreleased

Same spot: main's CFM docs line against the commit's #735 edit. Kept the docs line once and the fix line with #735; no `#733` left.

No other file conflicted (requirements/tiers/log.md auto-merged; requirements-lint passed).
