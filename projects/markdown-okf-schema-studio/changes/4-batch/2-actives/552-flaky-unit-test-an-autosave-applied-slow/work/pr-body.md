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

- [ ] New or changed tests (they fail on the previous code)
- [x] Requirements: No behaviour change (`SwRS-MDOKFSTUDIO-LIFE-173#S1` and `#S2` keep the same tests and markers)
- [x] Changelog: No user-facing change
- [ ] Local gates: <!-- filled before the first push -->
- [ ] Review
- [ ] CI green

## Known gaps

- Four other tests of the same file still wait on real timers; none was seen failing, so they stay as they are.
