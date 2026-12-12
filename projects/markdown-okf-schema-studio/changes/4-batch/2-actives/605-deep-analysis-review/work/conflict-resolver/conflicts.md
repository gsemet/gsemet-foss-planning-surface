# Conflicts, CR-605 rebase on origin/main

Rebase finished: 4 commits replayed (09184814, f2b6f286, bd50d3da, 090fc507), no merge commit.

## CHANGELOG.md (commit 1, 34b94709)

One hunk in "Unreleased": origin/main added the CR-606 "security: the sizes the preview reads and writes are bounded
(PR #698)" line, the CR added its "security: a repository can no longer turn on Java for PlantUML..." line at the same
place. Choice: keep both, origin/main's line first, then the CR's. No BOM (file starts with `# C`).

## requirements/tiers/log.md (no conflict marker, text merge defect)

Git merged both log sections without a blank line before `### CR-605`, which the log check refuses (line 13). Choice:
one blank line added before that heading. This edit is in the worktree, NOT committed (I may not commit): the Driver
must commit it (for example into the commit that owns the CR-605 log entry).

## Fast gate

Command: `just check` (in the worktree). First run: release-tests and requirements-lint failed on the log.md blank line
above (test_requirements_log x2). After the fix: `just check` passed, all 17 steps.
