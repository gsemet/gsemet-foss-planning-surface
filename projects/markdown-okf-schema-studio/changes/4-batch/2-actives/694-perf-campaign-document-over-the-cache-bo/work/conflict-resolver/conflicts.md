# CR-694 rebase conflicts

- Result: rebased onto origin/main (17f10de5), one commit, new head 58042f76b57fe03511b91dcc33dc35160faad363; worktree clean.
- Fast gate: `just check` at 58042f76: passed (all 18 steps, `unit` included; 882 s).
- open: none

## CHANGELOG.md, `## Unreleased`

- Conflict: main had added the CR-692 and CR-688 lines where this commit adds its "Test-only:" CR-694 line.
- Choice: kept both sides. The CR-694 line is first, then main's lines in their order. Commit message unchanged.
