# Conflicts: CR-572 restack onto CR-571 (12b4869a)

Rebase of f185d05 (3 commits) onto 12b4869a; new head 1e9c6e17da09513ae9ccab903bc60d67f1e1c82d. Not pushed.

## CHANGELOG.md, commit 561ecb7a (fix(render): draw Mermaid diagrams...)
Both sides added a line at the same spot (CR-573's line from the base, CR-572's line). Kept both, CR-573 first, then CR-572.

## CHANGELOG.md, commit 192a61af (docs: name the pull request in the changelog line)
Same spot: the base's CR-573 line against CR-572's line now ending ", PR #654". Kept CR-573's line, then the CR-572 line with ", PR #654" (the version of this commit; the earlier one without it dropped).

## requirements/tiers/log.md
No conflict. Checked after the rebase: blank line before and after the CR-572 entry, CR-573 entry follows after a blank line (third commit's restore applied cleanly). No BOM in CHANGELOG.md or log.md, as before.

## Checks
No merge commit: `just check-no-merge-commits 12b4869a` passed (3 commits, no merge commit).
Fast gate: `just check` run in the worktree after the rebase: passed (all 15 steps, 207.7 s); no failing lines.
