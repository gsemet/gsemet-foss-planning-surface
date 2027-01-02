## Summary

In a document without a schema, editing a text property in the properties table (the table that shows the document's front matter) could save something other than the typed text, with no message: `Fix for bug #12` was saved as `Fix for bug`, `Step 1: install` became a nested object, and `"1.0"` edited to `2.0` became the number 2. The typed text was read as YAML. A text value is now edited as text and saved as typed.

## Deliverables

Which box the table opens for a value that has no declared type (no schema, a field the schema does not declare, or types in a way the table has no control for (such as `oneOf`), or a string in a field typed `object`):

| Current value | Before | After |
| --- | --- | --- |
| Text | YAML box | Text box, saved as typed |
| Array, object, number, boolean | unchanged | unchanged |
| Empty (`title:`) | YAML box | YAML box (see Known gaps) |

## Changes

- `src/page/features/frontmatterValueEditor.ts`: a string value with no declared type opens the one-line text box instead of the YAML box. The host and the save logic do not change.
- Requirement `SwRS-MDOKFSTUDIO-FM-025` states the new behaviour, with a table-driven test of the typed-text cases (with no schema, and for a field the schema does not declare).

## Impacts

- Enter now saves such a value when it is one line (it added a line before); Shift+Enter adds a line. In a multi-line value Enter still adds a line and Cmd or Ctrl+Enter saves.
- The box uses the preview font and shows the value without YAML quotes.
- To turn a text value into a number, a list or an object, edit the source.

Without a schema, on Windows with the light theme. `Fix for bug #12` typed in the title editor, before and after:

![Before: YAML box](https://github.com/user-attachments/assets/11a8adde-0ce2-457b-8966-842fb2c1ae01)
![After: text box](https://github.com/user-attachments/assets/a72397ee-6aae-4a21-bf6e-4929c862e5a0)

The table after editing four values, before (text lost or changed) and after (kept as typed):

![Before: table after the four edits](https://github.com/user-attachments/assets/b8a50f72-24d4-414e-9f2d-99abb2cae114)
![After: table after the four edits](https://github.com/user-attachments/assets/e956e00c-78a0-4f75-8eb7-19c1e988c489)

## Blast radius

Grade: 1. One editor choice in the page; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (the five typed-text cases fail on the previous code, at 76eab68; the adjusted empty-box test and real-window scenario are not regression proofs)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 622a1ea, before the clean rebase onto #944 (now 07a9a35, same patch)
- [x] Review: reviewed before the clean rebase, committed as 07a9a35
- [x] CI green: at 07a9a35

## Known gaps

- An empty property (`title:`) still opens the YAML box, so `Step 1: install` typed there still becomes an object.
- A field the schema types `object` that holds a string can no longer be repaired in the table: a typed mapping is saved as a string and refused with "must be object". Edit the source.
- Two lines typed over a quoted value are saved as a quoted value with `\n`, not as a YAML literal block; the text is kept.
- The before and after captures were made on Windows only, in the light theme.

## Autonomous decisions

- A text value with no declared type is edited as text also when the document has a schema (a field the schema does not declare, or gives no single type), because it had the same loss.
- An empty value keeps the YAML box: it is how a list or a number is typed into an empty property.

🤖 Generated with [Claude Code](https://claude.com/claude-code)


