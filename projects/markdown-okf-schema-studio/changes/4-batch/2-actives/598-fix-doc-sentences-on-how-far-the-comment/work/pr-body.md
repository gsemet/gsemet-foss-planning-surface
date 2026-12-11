## Summary

A few sentences of the comment documentation, of the requirements and of the writing skill said that a comment highlight, or "Copy as Markdown", takes less than it really does: in these known limits the preview can take the whole top-level block around the selected passage. The sentences now say so. Wording only: no behaviour change.

## Deliverables

Corrected known limits, for the same behaviour as before:

| Selected passage | Before | After |
| --- | --- | --- |
| Words under a heading that opens an item of a tight list | the highlight starts at the heading, or at the item above it in a nested list | the highlight can take the whole list or quote around it |
| A tab item with display math, inside a note | the tab item is highlighted alone, with its label | the highlight can take the whole note |
| A definition list where display math follows a first paragraph ("Copy as Markdown") | a selection in the term or in that paragraph copies the whole list | a selection in that list, in another of its definitions too, can copy the whole list |

## Changes

- `docs/user/review-comments.md` and `docs/user/settings.md`: the three known limits above.
- The two requirements that state the same limits, and a dated entry in the requirements log.
- The writing skill: the tab item limit.

## Impacts

No visual change: documentation and requirement wording only.

## Blast radius

Grade: 1. Text only; a plain `git revert` restores the previous sentences.

## Autonomous decisions

- The limits are stated generally (the whole block around the passage) instead of listing exact shapes.
- The copy limit of a definition list says "can copy", not "copies": a selection in some other parts of that list copies only itself.

## Test plan

- [ ] New or changed tests (they fail on the previous code): no behaviour change
- [x] Requirements: wording of two SwRS and the log updated; `just requirements-update`, `just requirements-lint` passed at `f16d169`
- [ ] Changelog: no user-facing change
- [x] Local gates at `f16d169`: `just preflight` passed (on Windows, its static and security stages)
- [x] Review: approved, committed as `f16d169`
- [x] Verified at `f16d169`
- [x] CI green at `f16d169`

🤖 Generated with [Claude Code](https://claude.com/claude-code)
