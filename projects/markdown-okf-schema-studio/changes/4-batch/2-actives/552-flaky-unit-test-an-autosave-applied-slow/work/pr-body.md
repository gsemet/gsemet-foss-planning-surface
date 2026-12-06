## Summary

The unit test "an autosave applied slowly is in the document when the save runs, and the editor stays open" failed by chance on a loaded Windows machine (`the edit is not applied yet: no save`, `1 !== 0`) and passed on an immediate re-run. It raced two real clocks: a 60 ms `setTimeout` that delays the edit, and the event-loop rounds of `settle()`. Its sibling, "a frontmatter save still being applied ...", had the same race. Both tests now depend on no wall-clock time, so `just check` no longer fails by chance.

## Deliverables

None: a test-only change.

## Changes

- `test/session/saveCommand.test.ts`: the fixture takes an `editGate` promise that holds the slow edit until the test opens it; a local `gate()` helper builds it.
- Both tests run on Node's mock timers (`setTimeout` and `Date`) and tick the 5 ms poll of the bounded wait themselves, so neither a stall nor the bounded-wait deadline can end the wait early.
- Each test still asserts no save while the edit is pending (now also after several ticked polls), then opens the gate and keeps its previous checks. Test names, requirement markers and positions are unchanged. No change in `src/`.

## Impacts

No user-facing change; no visual change.

## Blast radius

Grade: 1. One test file; a `git revert` restores the previous tests.

## Test plan

- [x] New or changed tests: both tests rewritten on a gate and mock timers; the previous tests failed under a stall
- [x] Requirements: No behaviour change (`SwRS-MDOKFSTUDIO-LIFE-173#S1` and `#S2` keep the same tests and markers)
- [x] Changelog: No user-facing change
- [x] Race reproduced and gone (verified at 03f310f, same diff at c190b7f): two 100 ms stalls inside `settle()` make both tests fail at the base with `no save  1 !== 0` (the incident's message); with the change the same stall passes 9 of 9. Never opening the gate fails both tests on the saved-text checks, not on the "no save" assertions.
- [x] Local gates: `just check` passed (unit, requirements-lint, markers, exports, boundaries); `saveCommand.test.js` run 50 times in a row: 50 passes
- [x] Review: inspector approved round 1 (at 7078fc6; the same diff, rebased to c190b7f)
- [x] CI green: `gh pr checks 616` at c190b7f: static, static-windows, security, viewer-graph, visual-scope pass; heavy jobs skipped by design

## Known gaps

- Four other tests of the same file still wait on real timers; none was seen failing, so they stay as they are.
