# Conflicts, CR-577 restack onto CR-575 (8839caba)

Rebase `--onto` 8839caba; old head 22efc48. New head 59845c3b (3 commits, no merge commit).

## CHANGELOG.md, commit 9ff3534a (fix(render): stop deeply nested ...)
Both sides added a line at the top of "Unreleased" (HEAD: the heading-comment line, issue #636; CR-577: the nesting line).
Kept every line; moved the CR-577 line to the end of the Unreleased list (after the CR-575 line), as the brief asked ("CR-577's line last"). It still read `PR #TBD`.

## CHANGELOG.md, commit 22efc48 (docs: name the pull request ...)
Same hunk again. Kept HEAD's lines and the CR-577 line already at the end; set `PR #TBD` to `PR #656`. No other change.

## Other files
No conflict (log.md, SwRS files, src, tests applied cleanly). No BOM change (CHANGELOG.md has none).

## Uncommitted edit
`requirements/tiers/log.md`: added the missing blank line before `### CR-577: ...` (the CR-575 entry ran into it). Left uncommitted for the caller to commit.

## Fast gate
Command: `just check` (in the worktree) -> passed, all 15 steps (format, release-tests, compile, requirements-lint, check-min-vscode, check-boundaries, check-limits, check-exports, check-markers, check-settings, clip-kit-test, release-notes-check, unit, contracts, security), 206.9 s. Run with the log.md blank-line edit in the tree.
