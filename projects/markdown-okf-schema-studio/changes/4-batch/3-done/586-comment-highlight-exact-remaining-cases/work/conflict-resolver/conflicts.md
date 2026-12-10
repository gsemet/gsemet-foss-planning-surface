# CR-586 rebase conflicts

Rebase of 5e09fd9a onto origin/main (3701e616). New head: fa2f8c4168745c04e6b933351218d60282d16123
(commit message unchanged, no merge commit, not pushed).

## CHANGELOG.md, `## Unreleased` (one conflicted hunk)

- main added the CR-587 line (review watcher, PR #672); the CR added its CR-586 line.
- Choice: both kept, text unchanged. CR-586 sits above CR-587 (newest first).

## requirements/tiers/log.md (auto-merged, no conflict marker)

- Both entries are under `## 2026-12-10`: CR-587, then CR-586, text unchanged.
- The auto-merge had dropped the blank line before `### CR-586`: added back.

The 15 other files of the commit merged without conflict.

## Fast gate

`just check` (the fast gate named by change-requests-lifecycle.guidelines.md), run at fa2f8c41 in the worktree:
`check: passed`, every step passed (format, release-tests, compile, requirements-lint, check-min-vscode,
check-boundaries, check-limits, check-exports, check-markers, check-settings, clip-kit-test, release-notes-check,
unit, contracts, security); total wall time 230.1 s. The worktree was clean afterwards.

# Second rebase, after CR-588 (PR #674) merged

Rebase of 8b4c0f64 (3 commits) onto origin/main (b425e9d6). New head: 8f7f7f133026f2401a60058add66fb4c09a641b6
(commit messages unchanged, no merge commit, not pushed). Commits: 84bfc222, 4e448a5f, 8f7f7f13.

## Commit 1 (fa2f8c41 -> 84bfc222)

- CHANGELOG.md, `## Unreleased`: main added the CR-588 line, the CR its CR-586 line. Both kept, text unchanged,
  CR-586 above CR-588 (newest first).
- SwRS-MDOKFSTUDIO-REVIEW-226.md, "Verification notes": main added a second Method line (codeTarget.test.ts),
  the CR extended the first one. Kept the CR's first line, then main's added line.
- requirements/tiers/log.md (auto-merged): blank line before `### CR-586` was dropped, added back.

## Commit 2 (41ddfae0 -> 4e448a5f)

- CHANGELOG.md: the CR added `, PR #675` to its line, next to the CR-588 line. Both kept.

## Commit 3 (8b4c0f64 -> 8f7f7f13)

- SwRS-MDOKFSTUDIO-REVIEW-226.md, "Verification notes": the CR added a sentence on probe checks to the first
  Method line. Kept that line, then main's codeTarget.test.ts line. No other docs wording changed.

## Fast gate (second rebase)

`just check` (run with `--justfile` and `--working-directory` on the worktree), at 8f7f7f13: `check: passed`,
no failing step (format, release-tests, compile, requirements-lint, check-min-vscode, check-boundaries,
check-limits, check-exports, check-markers, check-settings, clip-kit-test, release-notes-check, unit, contracts,
security); total wall time 435.3 s. The worktree was clean afterwards.
