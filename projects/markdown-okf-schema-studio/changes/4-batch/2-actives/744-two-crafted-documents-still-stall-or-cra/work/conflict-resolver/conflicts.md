# CR-744 rebase onto origin/main (cea3e07f6)
Result: done, one commit replayed, 5968eef -> 976f69fda248c2ffd1473d4480fa32eedc31ba76; not pushed; worktree clean.
Fast gate: `just check` at 976f69fda: FAILED (exit 1) on release-tests and security; every other step passed, unit included.
- release-tests: `FAILED test/build/test_review_skill.py::test_watch_refuses_a_missing_file_before_any_wait` (took 5.6 s, limit 4 s, under load; 1083 others passed); rerun alone: passed.
- security: 221 of 222 pass; `builtPackage.test.js` "network use in the shipped code" lists only four files under `out/private/verifier/{base,head}/` (the Verifier's leftover copies, untracked; left in place).
Also run: `just requirements-lint` exit 0; `npm run compile` exit 0.
Full output: `work/gates/conflict-resolver-check-976f69fda.txt`.
open: none

## CHANGELOG.md, "Unreleased"
Both sides added one line at the top of the list. Kept both: CR-744 first (newest), then CR-743. No other line changed.

## Merged without conflict
`requirements/tiers/log.md` (CR-744's entry sits at the top of 2026-12-29). No other file conflicted.
`git range-diff` of the old and new commit differs only in the CHANGELOG context.
