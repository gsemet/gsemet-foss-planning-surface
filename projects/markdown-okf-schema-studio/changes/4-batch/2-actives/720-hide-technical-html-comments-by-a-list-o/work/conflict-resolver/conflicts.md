# CR-720 stack restack of 954f4eea onto 6fbeae83 (CR-712 branch)
result: rebased, one commit 2d9cffefff60173f5f6f557dc5a49da822c7a9cc, worktree clean, not pushed
gate: `just check` NOT run (prompt: low memory, no full suite); it is still due at this head before the push
narrow checks passed: compile; the 9 changed unit and security test files (90 tests, 0 failures); check-types, check-settings,
  check-limits, check-markers, check-exports, check-boundaries, embed-api-check, requirements-lint, requirements-ids-check, check-no-merge-commits
not run: test/embed/rendering.test.ts (ci-embed, needs packaging and Chromium)
open: none

## CHANGELOG.md, "Unreleased" (the only conflict)
- Sides: the base added the CR-721 and CR-719 lines; the CR added its CR-720 line.
- Choice: all lines kept, unchanged. CR-720 first (newest-first), then the base's lines in their order.

## Requested fix, not a conflict
- test/security/package-contract.test.ts line 219: `const hiddenComments =properties[` is now `const hiddenComments = properties[`, inside the CR's commit.

## Other checks
- Apart from CHANGELOG.md, the commit's added and removed lines are those of 954f4eea, except the space above.
- requirements/tiers/log.md merged without conflict; its CR-720 entry keeps its blank lines.
