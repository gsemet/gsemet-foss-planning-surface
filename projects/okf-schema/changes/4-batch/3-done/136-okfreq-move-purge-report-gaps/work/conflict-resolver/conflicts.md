# CR-136 rebase conflicts
rebase: done, 9597b8b replayed on origin/main 727a8bf, new head 654f7bf, one commit, tree clean
fast gate: the rules name none (long gate preflight not run). Run instead, with UV_PYTHON=3.12, all passing:
  `just style-check lint requirements-lint release-notes-check typecheck`; `just test` (3488 passed, 20 skipped, coverage 96.63%)
open: none

## requirements/tiers/log.md (one hunk, under 2026-12-28)

- Base side (CR-137, 0dc5a80): entry "Unreadable files and impossible dates give an error".
- Branch side (CR-136): entry "`okfreq move` and `okfreq purge` say what they did not see or rewrite".
- Choice: both entries kept, text unchanged, CR-136 first (newest first, as CR-135 sits above CR-134), then
  CR-137, separated by one blank line. No BOM before or after; LF.

## Merged without conflict

- The other 11 files of the commit were merged by git, `core.py`, `operations.md`, `okfreq-cli.md` and the
  coverage map among them. The row "Requirements moved to another scope" still reads "and each failure point".
