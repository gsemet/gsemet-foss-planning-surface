# Conflicts, CR-640 rebase onto origin/main (9a2aa98c)

- rebase: done, 2 commits (891287a2, d1548b66), no merge commit; not pushed
- fast gate: rules name none; ran `just changelog-refs origin/main --skip-missing`: "No line to update"
- open: none

## CHANGELOG.md (commit "chore: version 1.18.0"), one hunk
- main side: new Unreleased lines (CR-650 comment-save perf, CR-648 preview jump) plus the older lines without commit refs.
- version side: `## 1.18.0 - 2026-12-18` heading and the same older lines with their commit refs.
- chosen: empty `## Unreleased`, then `## 1.18.0 - 2026-12-18` holding the two new main lines first, then the version side's lines (with refs). Each line once; no duplicate. No BOM.
