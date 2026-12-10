# CR-583 rebase conflicts

Rebase of `chantier/batch-13/cr-583-fix-the-comment-write-save-timeout-of-th` on
`origin/chantier/batch-13/cr-581-follow-a-frontmatter-link-while-its-reso` (6c926a7a).
Head before: 50bdf822. Head after: 2cd8bfdd (4faa8105, 2cd8bfdd). Not pushed.

## Conflicted hunks

1. `CHANGELOG.md`, "Unreleased", commit af6fb0cc: the base added the CR-582 entry where this branch adds the
   CR-583 entry. Kept both, CR-583 first (newest on top, as in the commit), then CR-582.
2. `CHANGELOG.md`, same place, commit 50bdf822: it rewraps the CR-583 entry to add "PR #665". Kept the rewrapped
   entry, with `(CR-583 flaky-comment-write-save-timeout, PR #665)` whole on its last line, then CR-582.

The CR-580 and CR-581 entries are those of the base, unchanged. No BOM before or after.
`test/integration/commentWrite.test.ts` applied without conflict.

## requirements/tiers/log.md

Not touched by this branch, no conflict. Every heading has a blank line before it.

## Fast gate

`just check`: passed (exit 0, all 15 steps passed, total wall time 216.0 s). The tree was clean after it.
