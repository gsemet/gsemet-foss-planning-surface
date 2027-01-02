# CR-678 conflicts
rebase: done, 31f60ba6 -> f0dfa451 on 6f884641; not pushed. At 17:19:48, during the gate, something else rebased the branch onto origin/main (24afb542): head now 82f6f923, same tree as f0dfa451
fast gate: `just check` (check-restack.log, started at f0dfa451): FAILED, only step `unit` (8446 tests, 1 fail); every other step passed
  failing: test/build/testFileLimit.test.ts "the record of an overdue file never stops a process the runner did not start" (added by CR-678): 1 !== 0, stale.test.mjs took 24.4 s under load, over its 20 s limit
  alone: `fnm exec -- node --test out/test/build/testFileLimit.test.js`: 5 pass, 0 fail (that test 1.5 s). It fails under load, which is this CR's subject: needs a fix round
checks at 82f6f923: requirements_log.py --check passed; requirements-ids-check origin/main passed (0 ids added); worktree clean
open: none (conflicts); the gate failure above is not a conflict and is not fixed

## CHANGELOG.md
- Both Unreleased lines kept whole: CR-678 above CR-677 (newest on top, as the original commit placed it).

## requirements/tiers/log.md (merge=union, no conflict markers)
- One blank line was dropped between the CR-677 entry and the CR-678 heading: added back by hand. No duplicated entry, one date heading.

## Earlier rebase (f3664a6e -> 77243475, onto 8fb2c773)
- log.md: one blank line added between the CR-676 and CR-678 entries, amended into 31f60ba6; both entries whole.
