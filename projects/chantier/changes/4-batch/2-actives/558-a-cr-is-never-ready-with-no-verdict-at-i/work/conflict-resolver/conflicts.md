# Conflicts: CR-558 rebased on CR-556 (c83fb21b), commit 2c4ce9cf replayed as 366767ed

## skills/chantier/references/topics/conflicts.md (one hunk, three bullets)
- Bullet "A rebase during which a conflict was resolved": kept HEAD's (CR-556) "(started with `brief inspector <cr>`, unchanged)"; CR-558 did not touch it.
- Bullet "Every `ship` after a rebase with a resolved conflict": kept CR-558's text (first such `ship` voids, same head again with `--conflict` voids nothing more); CR-556 did not touch it.
- Bullet "A conflict-resolver's reply": kept HEAD's "(started with `brief conflict-resolver <cr>`, unchanged)".

## skills/chantier/scripts/cli/tests/test_brief_bytes.py (two hunks)
- Module docstring: kept CR-556's clause and appended CR-558's "for the stack driver by its line that reads a `ship` output whole (CR-558)".
- BRIEF_BYTES: cr-driver 8_300 and release-driver 7_700 from HEAD (CR-558 changed them only against the old base); stack-driver 7_900, measured on the merged tree (7_848 bytes; 7_800 fails).

## Fast gate
`just check` (lint, test, release-notes) in the worktree at 366767ed: 3530 passed, 39 skipped; release-notes ok.
