## Summary

The user guide gave the wrong place for two preview toolbar buttons, so a reader looking for them searched the wrong row. It said the Fold button is in the fifth row of a toolbar that has four, and that the TOC button sits next to the Width button.

## Deliverables

| Button | User guide before | User guide now |
|---|---|---|
| Fold | fifth toolbar row | third toolbar row |
| TOC | next to the Width button | fourth toolbar row |

## Changes

- `docs/user/folding.md`: the Fold button's row.
- `docs/user/settings.md`: the TOC button's row, and the paragraph rewrapped.

## Impacts

No visual change. Documentation only.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests: none, documentation only
- [x] Requirements: No behaviour change
- [x] Changelog: No user-facing change
- [x] Local gates: `just check` passed at c511026 (carried from 85ad488)
- [x] Review: approved at c511026 (carried from 85ad488)
- [x] CI green at c511026

🤖 Generated with [Claude Code](https://claude.com/claude-code)
