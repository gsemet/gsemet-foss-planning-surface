# Conflicts, CR-571 rebase on origin/main (dc6771aa)

## CHANGELOG.md, "Unreleased" (commit d8351369, CR-573)
- HEAD side: the CR-576 test-only line. Branch side: the CR-573 Auto width line.
- Choice: both lines kept, CR-576 first, CR-573 after. No BOM (file starts "# C" as before).
- The other 3 commits applied without conflict.

## requirements/tiers/log.md
- After the rebase, `### CR-571` had no blank line before it (line 19 was the CR-573 entry's last line).
- Fixed in the working tree and staged (`git add -- requirements/tiers/log.md`). NOT committed: my role may not commit.
  A commit is still needed: `docs: add the blank line before the CR-571 requirements log entry` (or fold into 0abcb973).
- Every other `### CR-` heading has one blank line before it.

## Fast gate
`just requirements-lint` and `just check` (run in the worktree, with the log.md fix staged): all steps passed, "check: passed" (355 s).
