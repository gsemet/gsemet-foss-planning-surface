## Summary

In a document without a schema, editing a text property in the properties table (the table that shows the document's front matter) could save something other than the typed text, with no message: `Fix for bug #12` was saved as `Fix for bug`, `Step 1: install` became a nested object, and `"1.0"` edited to `2.0` became the number 2. The typed text was read as YAML. A text value is now edited as text and saved as typed.

## Deliverables

Which box the table opens for a value that has no declared type (no schema, a field the schema does not declare or gives no single type, or a string in a field typed `object`):

| Current value | Before | After |
| --- | --- | --- |
| Text | YAML box | Text box, saved as typed |
| Array, object, number, boolean | unchanged | unchanged |
| Empty (`title:`) | YAML box | YAML box (see Known gaps) |

## Changes

- `src/page/features/frontmatterValueEditor.ts`: a string value with no declared type opens the one-line text box instead of the YAML box. The host and the save logic do not change.
- Requirement `SwRS-MDOKFSTUDIO-FM-025` states the new behaviour, with a table-driven test of the cases above.

## Impacts

- Enter now saves such a value (it added a line before); Shift+Enter adds a line.
- The box uses the preview font and shows the value without YAML quotes.
- To turn a text value into a number, a list or an object, edit the source.

## Blast radius

Grade: 1. One editor choice in the page; a plain `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Known gaps

- An empty property (`title:`) still opens the YAML box, so `Step 1: install` typed there still becomes an object.
- A field the schema types `object` that holds a string can no longer be repaired in the table: a typed mapping is saved as a string and refused with "must be object". Edit the source.

## Autonomous decisions

- A text value with no declared type is edited as text also when the document has a schema (a field the schema does not declare, or gives no single type), because it had the same loss.
- An empty value keeps the YAML box: it is how a list or a number is typed into an empty property.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
