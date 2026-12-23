## Summary

On a page whose Markdown holds a `% text` comment line (a line MyST hides from the rendered page), a reviewer could select text and press **Comment**, and nothing happened. A `% text` line stays in the page as a DOM comment node, and the code that reads a selection failed on it. The comment box now opens, wherever the line is, and copying a selection puts its Markdown on the clipboard again.

## Deliverables

| Gesture on a page with a `% text` line | Before | After |
| --- | --- | --- |
| **Comment** on a word or a triple-clicked paragraph, the page ending in that line | no box | box opens |
| Triple click on a list item or definition that ends with such a line | no box | box opens |
| Ctrl/Cmd+C on a bold word, the page ending in that line | the Markdown is not copied | its Markdown is copied |
| Dragging the end of an existing comment, the page ending in that line | nothing changes | the comment moves |

## Changes

- `src/page/features/rawCopy.ts`: the adapter that reads the page's DOM answers for a node that is neither a text nor an element as for a node with no name, class or attribute. The node stays a child, because a selection offset counts it.
- Requirements: a new review scenario says a `% text` line does not change the selection sent, and a note on the raw copy that the line does not stop it; the known issue about the box staying closed is removed, and a new one records the Save refusal listed below.
- `CHANGELOG.md`: besides its new line, the earlier performance line drops what it said about pages holding a `% comment` line.
- Tests: one unit test, and a Chromium test file with real selections, added to the files CI runs with Chromium required (`package.json`, `test/build/test_workflows.py`).

## Impacts

The comment box opens, a comment's ends can be dragged and the raw copy works on pages with a `% text` line. No other visual change.

Selecting `words` on a page ending in `% a comment line`, then **Comment**:

| Before (`d2b79f1`) | After (`3d2c2b1`) |
| --- | --- |
| ![The Comment button shows and no box opens](https://github.com/user-attachments/assets/3a801bb2-82f7-46e2-9c7b-d76f9e524dd5) | ![The comment box opens, quoting words](https://github.com/user-attachments/assets/bacd3166-af8b-47b9-b13e-4a8e52d676a6) |

## Blast radius

One object in the page's code, used by the comment box, the comment grips and the raw copy. Elements and texts are read as before; a plain `git revert` restores the previous behaviour.

Grade: 1

## Autonomous decisions

- The raw copy is named in the changelog line, since the same fix restores it.
- A known issue about the Save refusal is added to the requirements, which describe what the extension does today.

## Known gaps

- **Save is still refused when a `% text` line comes right after the paragraph, list, quote, `:::` note, definition list or table the passage ends in, with no blank line.** The box opens, then Save answers "The comment cannot be placed here." A blank line before the `% text` line avoids it, and a line inside the quote, note or list item does not cause it. On the page `one`, `% a comment line`, `two`, this is the case for `one`, not for `two`. The refusal comes from where the host writes the thread's markers, which this PR does not change.
- A triple click on the last paragraph of a page shows no **Comment** button, with or without a `% text` line.

## Test plan

- [x] New or changed tests (they fail on the previous code): 9 of 44 fail on `d2b79f1`, all pass at `3d2c2b1`
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `3d2c2b1` (carried from `35b6721`; since then only changelog lines changed): `just check` passed, then the audit, Sphinx contract, requirements report and security scan stages of `just preflight` passed, run one by one. `just preflight` as one command does not finish on a Windows machine with Chromium: its `clean` step removes a bundle that one spec-page test needs, and that test then never exits.
- [x] Review: approved at `3d2c2b1`
- [x] Verified at `3d2c2b1`
- [x] CI green at `3d2c2b1`

## Internal references

CR-667 comment-box-stays-closed-with-percent-line.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
