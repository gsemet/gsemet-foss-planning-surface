## Summary

Two situations could make the preview of a document fail with an error instead of showing the page, one of them with context tags. Earlier changes already fixed both, but no test guarded those documents. This change adds the tests and writes the behaviour into the requirements, so the failures cannot come back unnoticed.

Stacked on #919: merge that one first.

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

- [x] New or changed tests (they fail without the earlier fixes), at ccff1d1 (carried from 3fe8b9a by a rebase without conflict)
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update` leaves nothing to commit, at ccff1d1 (carried from 3fe8b9a by a rebase without conflict)
- [x] No user-facing change, so no changelog line
- [x] Local gates: `just check` passed at ccff1d1 (carried from 3fe8b9a by a rebase without conflict)
- [x] Review: approved at ccff1d1 (carried from 3fe8b9a by a rebase without conflict)
- [x] CI green at ccff1d1 (the jobs that run on a pull request; the others are skipped)

## Autonomous decisions

- The second failure was to be fixed here, but the base branch already holds that fix, so only its tests and requirement are added, with no changelog line.

## Internal references

- CR-750, batch-16.
