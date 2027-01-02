# CR-748 rebase conflicts
result: rebased a740de45f onto 68d5de919, 1 commit, head fd79289163f0a402931036377d5a7f430778c0b7; not pushed
fast gate: `just check` not run (low memory, by the order)
run instead, all exit 0 (on the staged tree that `rebase --continue` then committed):
`requirements_log.py --check requirements/tiers/log.md` (failed once, fixed, then passed), `just check-limits`, `just requirements-lint`, `just compile`
`node scripts/node-test.mjs unit <the 7 compiled test files of this CR>`: 123 pass, 0 fail
open: none

## test/core/myst/confLocator.test.ts
Both sides added a test at the end of the file, sharing one closing `});`.
Kept both: the base's "D29: fallback candidates are checked concurrently" first, then this CR's two-dots test, each with its `@tests_req` markers. No test body changed.

## requirements/tiers/log.md (auto-merged, no conflict marker)
The merge left no blank line before this CR's `###` heading; added it with `scripts/requirements_log.py`. All entries kept.

## CHANGELOG.md (auto-merged)
This CR's one entry is present; the base's entries are unchanged.
