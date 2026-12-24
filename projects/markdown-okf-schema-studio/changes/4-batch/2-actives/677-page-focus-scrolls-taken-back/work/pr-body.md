## Summary

Two things went wrong when the focus moved in the preview. When a key or a button moved the focus to an element out of view, the page could be put back where it was right after its height changed, leaving that element out of the window. When the find bar or a confirmation closed, giving the focus back scrolled the page to it, away from the match just found. Now the first keeps the page where the focus move put it, and the second does not move the page.

## Deliverables

Measured in headless Chromium, window 800x600, before and after the change:

| Action | Before | After |
|---|---|---|
| Escape in the find bar, a block had the focus before Ctrl+F | page scrolls back to that block | page stays on the match; the block has the focus |
| Cancel or Escape in a confirmation | page scrolls to the focused element | page does not move; the element has the focus |
| Arrow key in a radio group taller than the window, during a height change | focused option above the window | focused option in the window |
| Item added to a list field taller than the window | focused input above the window | focused input in the window |

The same "kept in view" applies to tabs chosen with the arrow keys, the other list field moves (handle, drag and drop, remove, Backspace, Enter), Shift+Tab from a Copy button back to its code block, and Reply pressed on an empty comment.

## Changes

- The focus calls that move the page on purpose now run through the page's existing "own scroll" wrapper, so the new place is kept and reported once. It is passed to the radio group, tab, code copy and inline comment modules.
- Closing the find bar or a confirmation or file picker gives the focus back with `preventScroll: true`.
- Focus calls that do not move the page are unchanged.
- Requirements, `docs/scroll-anchoring.md` and `CHANGELOG.md` follow.

## Impacts

No visual change: only where the page rests after these actions, as in the table above. The file picker and confirmations closed this way exist in an embedded page only; VS Code does not open them.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2. It touches how several page features move the focus; each call changes in the same small way and a revert restores the previous behaviour.

## Autonomous decisions

- Which focus calls changed was decided by a browser run on the previous code: a call that does not move the page was left alone.

## Known gaps

- Scrolls the browser makes itself (the caret while typing, Tab, dragging a selection) are still not kept, so a key pressed after Escape acts from the element that got the focus back and may bring the page to it.
- ArrowUp on the drag handle of a list field item closes the field's editor, as before this change.

## Human decisions

- A focus move that scrolls on purpose keeps the page where it was put.
- Closing the find bar or a dialog does not move the page, even when a block had the focus before.
- Only the focus calls a browser run shows moving the page are changed.

## Test plan

Requirements changed (all `SwRS-MDOKFSTUDIO-`), with their source and test files:

| Requirement | Source | Tests |
|---|---|---|
| `WORK-020` | `checkboxes.ts`, `frontmatterListEditor.ts`, `tabs.ts`, `codeCopy.ts`, `inlineThread.ts` | `ownScroll.test.ts`, `ownScrollInChromium.test.ts` |
| `PREVIEW-041` | `findBar.ts` | `modules/findBar.test.ts`, `ownScrollInChromium.test.ts` |
| `EMBED-022` | `hostDialogs.ts` | `hostDialogs.test.ts`, `ownScrollInChromium.test.ts` |
| `MDEXT-006` | `checkboxes.ts` | `ownScroll.test.ts`, `ownScrollInChromium.test.ts` |
| `MYST-023` | `tabs.ts` | `ownScroll.test.ts` |
| `GFM-010` | `codeCopy.ts` | `ownScroll.test.ts` |
| `REVIEW-030` | `inlineThread.ts` | `ownScroll.test.ts` |
| `FM-026` | `frontmatterListEditor.ts` | `ownScrollInChromium.test.ts` |

- [x] New or changed tests (they fail on the previous code; the control cases that also pass before are a focus move to an element already in view and the find bar after a height change)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `a5db4e5`: `just check` passed
- [x] Review: approved, committed as `a5db4e5`
- [x] Evidence: before at `2ad9205`, after at `a5db4e5`
- [x] Verified at `a5db4e5`
- [x] CI green at `a5db4e5`

## Internal references

CR-677 page-focus-scrolls-taken-back.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
