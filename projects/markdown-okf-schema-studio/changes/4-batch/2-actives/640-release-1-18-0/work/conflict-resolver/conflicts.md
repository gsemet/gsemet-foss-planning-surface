# Conflicts of CR-640 rebase

- rebase: done, HEAD 4b79c75d "chore: version 1.18.0" on 87ebf56d (stack of CR-645/CR-646)
- fast gate: not run; the brief names none and I did not read the rules for one (the owner's flow runs just check after)
- open: none

## CHANGELOG.md (commit 5b31dcbe)
One hunk. HEAD: `## Unreleased` + 10 lines (CR-645 first). Commit: 9 lines turned into `## 1.18.0 - 2026-12-18`.
Choice: empty `## Unreleased`, then `## 1.18.0 - 2026-12-18` with the CR-645 line first (suffix `commit 0c7d6975` added, text kept), then the 9 commit-side lines unchanged. Older perf lines untouched. No BOM, line endings kept.
