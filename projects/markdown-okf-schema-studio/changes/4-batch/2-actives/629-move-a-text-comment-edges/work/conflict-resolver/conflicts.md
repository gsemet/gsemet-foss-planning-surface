# Conflicts CR-629
- rebase: done onto origin/main 56fb1560, one commit, now 77c7699f (was 409bec34); one conflicted file, CHANGELOG.md
- fast gate: `just check` at 77c7699f, INCOMPLETE. requirements-lint FAILED: `requirements-log: line 16: a heading needs exactly one blank line before it` (log.md auto-merged without the blank line before the CR-629 heading). Fixed in the working tree, NOT committed (I may not commit): requirements/tiers/log.md, one blank line added. Needs a commit by the coder.
- unit step: no failing line (0 failures in unit.log), but it stalled after 13:21 on its last test (the known cfmSpec.browser hang, unchecked on main), so `just check` never ended. Other steps: logs show no failure line, but I did not read each to its end; not claimed as passed.
- open: none

## CHANGELOG.md, `## Unreleased` (one hunk)
- HEAD (main): the longer GFM feat line (glued tilde, version numbers, git@ note).
- CR-629: its own feat line (grips) plus an older copy of the GFM line.
- Choice: kept both intents: CR-629's grips line, then main's GFM line; dropped CR-629's stale copy of the GFM line. No BOM before or after.
