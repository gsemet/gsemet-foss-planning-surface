# CR-720 rebase of f572294 onto origin/main db8e5200
result: rebased, one commit 954f4eea7027571b8d604009e22f203cbb8f1dbc, worktree clean, not pushed
gate: `just check` at 954f4eea: passed (all 18 steps; unit and security 0 failures)
also passed: compile, check-settings, requirements-lint, requirements-ids-check, embed-api-check, check-no-merge-commits, ci-embed (31 passed, 1 skipped)
open: none

## CHANGELOG.md, "Unreleased" (the only conflict)
- Sides: main added the CR-710, CR-707, CR-705 and CR-704 lines; the CR added its CR-720 line.
- Choice: all lines kept, unchanged. CR-720 first, then main's lines in their order.
- "Ours first" in the order: read as the CR's line (git calls main's side "ours" in a rebase). It also matches the file's newest-first order.

## requirements/tiers/log.md (merged by `merge=union`, no conflict)
- The blank line before the CR-720 `###` heading was lost; added back by hand.
- `just requirements-update` changed nothing else.

## Other checks
- Apart from CHANGELOG.md and the log, the commit's added and removed lines are the same as f5722941's.
- `just dev` run first: uv.lock moved okf-schema to 0.22.0.
