## Summary

Many scenarios of the editing requirements named no test, so nothing showed that the product still did what they say. Every editing scenario now names a test that checks it. Writing those tests found seven bugs in edit mode and one in copying, which are fixed here.

## Deliverables

On `main`, 206 of the 745 editing scenarios had no marked test; at `b02a524` none lacks one.

| Fixed bug | What you notice now |
| --- | --- |
| Block move shortcut in a table cell editor | it moves nothing and no longer reaches VS Code |
| Block move that got no answer | its insert bar is no longer left marked as pending |
| Keyboard navigation in an admonition or other container | included blocks are passed over |
| Inline code next to a lone backtick | the text is left as it is instead of a broken run of backticks |
| Rich text pasted as Markdown | code blocks keep their blank lines |
| GitHub alert in a document with lone CR line endings | it renders as an alert |
| Blank lines inside a code or math directive | no longer shown as blank-line blocks, and line markers stay on their line |
| Copy inside, from or into the current side of a side-by-side change card | the clipboard holds the Markdown of the block |

The table of scenarios with their tests, and the temporary breaks that made each new or completed test fail, are in a comment below, and the marker corrections in another.

## Changes

- One commit per bug fix, and one commit with the tests and requirement rows; the copy fix and the changelog come after it.
- New test files beside the existing ones; large groups of tests moved unchanged, with their markers, to keep files under the size limit.
- Markers that named another scenario are moved.
- Requirement rows that disagreed with the product now describe it; each is listed in `requirements/tiers/log.md`.

## Impacts

No screenshot: the fixes change behaviour (keys, paste, rendering of rare inputs), not the look of a page.

## Blast radius

- **2**: small changes in several edit mode features and in the rendering of code directives; each fix is its own commit and can be reverted alone.

Grade: 2

## Autonomous decisions

- Where a requirement row contradicted the product or another row and the behaviour is reasonable, the row was corrected, not the product.
- No scenario was removed.
- Tests and requirement rows are in one commit, not one per part of the work; the copy fix carries its own tests and notes.

## Human decisions

- A bug found by a test is fixed in the same change, with a test.
- The use case walks of the editing area came in an earlier change; this one covers the scenarios.

## Known gaps

- Three behaviours are left as they are and need a choice: a sample inserted with the caret inside a paragraph splits it; 10 px above a horizontal rule, at the left edge of the column, a click deletes the block above; one branch of the figure editor cannot be reached with a pointer.
- In a tab holding two code directives where the first ends with a blank line, a line marker on a line of the first can mark a line of the second.
- Visual captures and real VS Code tests were not run locally.
- The full local check was not run again after the copy fix; only the targeted tests were.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line per fix under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at `4e2742f`; at `b02a524`, targeted tests, limits, markers and requirements lint
- [x] Review: approved, committed as `b02a524`; the requirement notes after it, approved too
- [x] CI green at `5d02648`

## Internal references

CR-709, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
