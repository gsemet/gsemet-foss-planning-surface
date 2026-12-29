## Summary

The preview showed a `+++` line above the code of every `{code-cell}`, although the author wrote none. The parser returns a code cell wrapped in the same kind of node as a `+++` line (the MyST block break), and the preview took one for the other.

## Deliverables

For a document holding only this:

````markdown
```{code-cell} python
print(1)
```
````

| | The preview shows |
| --- | --- |
| Before | `+++`, then the code, then the output note |
| After | the code, then the output note |

The same holds for a cell in a note, a quote, a list item, an alert, context tags or an included document.

## Changes

- The preview recognises the wrapper of a code cell by its kind and shows only its content.
- A `+++` line written by the author behaves as before: text inside a container, no text at the root.
- Tests for a code cell at the root, in a note, a quote, a list item, an alert and context tags, after a `+++` line and in an included document, and one more row in the requirement for `+++` lines.

## Impacts

Code cells no longer show the stray `+++` line. Their code, output note and warnings are unchanged.

The preview in headless Chromium, with the VS Code side stubbed, light theme:

| Before (c83b861) | After (a6d2749) |
| --- | --- |
| ![Before: a +++ line above the code cell](https://github.com/user-attachments/assets/a54bae1c-37f0-4147-80ed-39cd0b02cdaa) | ![After: the code cell and its output note, no +++ line](https://github.com/user-attachments/assets/917388aa-987d-4c1a-b067-37830aa13ab7) |

## Autonomous decisions

- Only the line brought by code cells is removed. A `+++` line the author writes inside a note, a quote, a list item or an alert is still shown as text, as the current requirement asks.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests (on c83b861, 11 of the 12 new tests fail; the twelfth checks that a written `+++` line stays text and passes there too)
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update` (at a6d2749)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at a6d2749
- [x] Review: approved, committed as a6d2749
- [x] CI green at a6d2749 (jobs that only run on `main` are skipped)

## Internal references

CR-735 a-code-cell-shows-no-stray-line, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

