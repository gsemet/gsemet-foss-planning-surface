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
- Tests for each place a code cell can be, and one more row in the requirement for `+++` lines.

## Impacts

Code cells no longer show the stray `+++` line. Their code, output note and warnings are unchanged.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`
- [ ] Review
- [ ] CI green

## Internal references

CR-735 a-code-cell-shows-no-stray-line, batch-16.
