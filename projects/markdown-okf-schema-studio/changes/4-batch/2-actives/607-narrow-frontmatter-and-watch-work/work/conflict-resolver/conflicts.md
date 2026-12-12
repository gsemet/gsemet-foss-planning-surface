# CR-607 conflicts: rebase of the branch on origin/main (500e902d)

Result: two commits on origin/main, no merge commit, clean tree. New heads: bdb0c75a (perf) and 55b0cadf (fix, the editLock round 2).
The PR head was 37d203fb / 60d413bd before; the branch needs a push with --force-with-lease (not done here).

## Hunks

1. CHANGELOG.md, commit 1 (conflict, "Unreleased"): both sides added a line at the top. Kept both: the CR-606 `security:` line
   (PR #698) first, then the CR-607 `perf:` line, then the existing lines. No marker left, no BOM (the file starts "# C").
   Commit 2 did not touch CHANGELOG.md.

2. requirements/tiers/log.md (no conflict marker, but a wrong silent merge that `just check` caught: requirements-log
   "a heading needs exactly one blank line before it"). Both sides inserted a section under `## 2026-12-12`
   (CR-606 by origin/main, CR-607 by the branch), git put CR-607's heading right after CR-606's `- Tests:` line with no
   blank line, and replaying commit 2 (which edits the CR-607 heading and body) then duplicated the `### CR-607` heading.
   Choice: kept CR-606, then CR-607, then CR-604, with one blank line between them. The CR-607 section is the one of
   60d413bd (round 2: the "Round 2" paragraph, `Changed (proposed): SwRS-MDOKFSTUDIO-BLOCK-191`, the round 2 sources and tests).
   To keep each commit clean, that final CR-607 text was put in commit 1 while resolving it (commit 2 then applies with
   no change to log.md); so the "Round 2" log text now sits in the perf commit instead of the fix commit. The final tree is the same.
   The rebase was redone twice from 60d413bd to get this (the first two runs left the duplicated heading in commit 2).

3. Everything else (src, test, requirements/tiers swrs/strs, index files) merged without conflict; the second commit
   (editLock fix) applied with no conflict.

## Gate

Command: `just check` (in the worktree), after the final rebase.
Result: passed (all 17 steps, total 201.4 s, including release-tests and requirements-lint). No re-run needed for the known
test_review_skill flake: it did not occur in the final run.
An earlier run on the first rebase failed requirements-lint and release-tests (test/build/test_requirements_log.py, 2 tests) because of hunk 2; fixed as above.
