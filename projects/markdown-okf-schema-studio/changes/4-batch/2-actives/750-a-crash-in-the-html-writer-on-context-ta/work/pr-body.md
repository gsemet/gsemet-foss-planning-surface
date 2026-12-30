## Summary

Two situations could make the preview of a document fail with an error instead of showing the page, one of them with context tags. Earlier changes already fixed both, but no test guarded those documents. This change adds the tests and writes the behaviour into the requirements, so the failures cannot come back unnoticed.

## Deliverables

| Behaviour | Guarded by |
| --- | --- |
| A document with context tags renders without an error | new tests in `test/core/render/contextTagDepth.test.ts` |
| A document with wikilinks renders without an error | new tests in `test/core/render/mystFeatures.test.ts` |

## Changes

- Tests for both situations.
- Requirements: one new context tag scenario, one new wikilink scenario, their verification notes and a log entry.

## Impacts

No behaviour change and no visual change: nothing under `src/` changes.

## Blast radius

Only tests and requirements change; a plain `git revert` restores the previous state.

Grade: 1

## Test plan

- [x] New or changed tests (they fail without the earlier fixes), at 3fe8b9a
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update` leaves nothing to commit, at 3fe8b9a
- [x] No user-facing change, so no changelog line
- [x] Local gates: `just check` passed at 3fe8b9a
- [x] Review: approved at 3fe8b9a (carried from 37772e9 by a rebase without conflict)
- [ ] CI green

## Autonomous decisions

- The second failure was to be fixed here, but the base branch already holds that fix, so only its tests and requirement are added, with no changelog line.

## Internal references

- CR-750, batch-16.
