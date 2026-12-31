# CR-753 rebase on cr-751 (5b61255ae)

result: rebased, 2 of 2 commits, new head b6c4dc6a8 (4365cb058 below it); tree clean; not pushed
gate: `just check` NOT RUN (the prompt said no heavy suites); no result for it at this head
run instead: `just compile` pass; `just requirements-lint` pass (0 errors, 44 warnings)
log: `scripts/requirements_log.py requirements/tiers/log.md` answered "unchanged"
open: none

## CHANGELOG.md, `## Unreleased` (commit 38900e54a)

Both sides added a first line. Both kept: CR-753's `feat:` line above CR-751's `fix:` line
(newest first). The second commit (9c4d0e01a) replayed with no conflict.

## Merged by git without conflict

`requirements/tiers/log.md` is the only other file changed both by the new base and by CR-753.
