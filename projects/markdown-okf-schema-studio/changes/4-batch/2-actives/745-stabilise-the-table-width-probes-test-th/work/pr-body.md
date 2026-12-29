## Summary

Two tests were red although nothing they protect was broken. A table width test failed now and then on a slow machine, so a sound change looked broken. The acceptance test of the stale preview failed in the heavy CI run, because the text it pasted as one that cannot render now renders.

## Deliverables

| Test | Before | After |
| --- | --- | --- |
| Table width | Counted every reading of an element during ten frames, so a second layout pass failed it | Starts on a page at rest and counts per layout pass |
| Stale preview (acceptance and walk) | Pasted a text expected to overflow the renderer | Pastes a plain paragraph and makes its render fail |

The second pass came from the hint the toolbar shows when a page loads: it opens, then closes with an animation, and each step runs a layout pass.

## Changes

- The table width test waits for the toolbar hint to end. At least one pass must follow the change of height, and each pass must read each of the three elements exactly once.
- The stale preview test and its walk simulate the render failure with the existing test hook. They still check the stale status with its reason, the last good page, and the recovery after an undo.
- The project guidelines name this exception to the rule that a walk fakes no host answer.

## Impacts

No visual change and no product code: tests, the project guidelines (the new exception) and one related sentence of `docs/how-we-test.md`.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests: the old table width test fails when an extra layout pass is forced, the new one passes; it still fails on both defects it guards
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed before the clean rebase that gave b9c2687, which left the commit unchanged
- [x] Review: at b9c2687
- [x] CI green at b9c2687; in the manually started run, the real VS Code acceptance job `acceptance (rendering-core)` passes. Two other jobs of that run, `acceptance (gfm)` and `acceptance (palette-slash)`, timed out waiting for the Studio page to be ready; both passed on `main` and in the earlier run of this change

## Autonomous decisions

- The render failure is simulated instead of produced by a real text. The acceptance test no longer shows a real text failing; in exchange, no renderer fix can turn it red again.
- That needs an exception in `requirements/guidelines/project.guidelines.md`; merging this pull request approves it.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
