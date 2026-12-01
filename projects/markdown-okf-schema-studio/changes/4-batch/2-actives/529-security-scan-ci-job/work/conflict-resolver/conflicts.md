# Conflicts: CR-529 rebase on origin/main (0e7bcf5f)

Rebase of 7 commits; commits 1-5 replayed clean before this run, 6-7 replayed clean after the one conflict below.
Result: branch `chantier/batch-11/cr-529-fix-the-hol-scan-findings-and-add-a-secu` is 7 commits over origin/main, 0 merge commits, working tree clean.
Head: 3aa38348.

## Hunk 1: requirements/tiers/log.md (commit "build: add the Codex plugin manifest to the writing skill", was c7322ad5, now 86cb3624)

Both sides added a dated entry at the top of `## 2026-12-01`.
- main (HEAD): "The host serves the includes of a diagram from the base its render wrote (CR-526)".
- CR: "The writing skill has a Codex plugin manifest (CR-529)".

Choice: kept both entries whole, unedited. The log is newest first (CR-526 sits above CR-521 on main), so the CR-529 entry goes on top, then CR-526, then the existing CR-521 entry. Conflict markers removed, one blank line between entries, no BOM (the file starts with `# U` as before), LF line endings kept.
Staged with `git add -- requirements/tiers/log.md`, then `GIT_EDITOR=true git rebase --continue`.

No other file conflicted: the remaining commits (build: pin the security scan tools..., ci: scan for secrets...) replayed without conflict.

## Fast gate

Command, run in the worktree:
`uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .`
Result: exit 0, "1231 requirements, 0 errors, 26 warnings". The 26 warnings are W2 "Broken cross-link" lines on palette-slash SwRS files (PALETTE-092, 109, 153, 203, 217, 264: link-looking text such as `url`, `a.png`); none names a file this rebase touched (log.md, CORE-074, CORE-075, rendering-core/index.md). Not compared against a baseline run on origin/main.
