## Summary

In the Studio preview, searching for text that sits only in a folded section unfolded the section and left the page where it was, with the match out of view. More generally, when the height of the page had just changed, a scroll the page made on your behalf (next find match, block selection, a heading of the contents column, a link) could be taken back or stop at the wrong place.

The page now goes where you asked and stays there.

## Deliverables

What happens after a height change, before and after:

```mermaid
sequenceDiagram
    participant A as Action (find, selection, ...)
    participant S as Scroll handling
    participant F as Next animation frame
    A->>S: scroll to the match
    Note over S: page height changed in the same frame
    F->>S: settle the layout
    Note over S: before: position of before the action is restored
    Note over S: after: the new position is kept and reported to the host
```

The one new function, used by every place that scrolls on purpose:

```ts
rt.scroll.ownScroll(() => element.scrollIntoView({ block: 'center' }));
// a scroll that moves the page becomes the anchor; one that moves nothing keeps nothing
```

## Changes

- `ownScroll` in `src/page/features/scrollCore.ts`, used by the find bar (typing, opening with a query, Enter, Shift+Enter, F3, the three options), block and blank line selection, structural navigation, opening another block's editor, the issue badge and the label rename field. A content update still restores the reading place as before.
- Contents column, links and the line marker measure the page again before computing their target when blocks moved.
- Requirements, `docs/scroll-anchoring.md` and `CHANGELOG.md` are updated.

## Impacts

The find match, the selected block, the heading or the link target is in view after a height change, including a folded section that unfolds for a match.

No screenshot: the change is where the page rests after a scroll, not how it is drawn.

Not covered:

- The scrolls the browser makes itself (the caret while typing in a field, Tab to a control, dragging a selection to the edge) can still be taken back in the frame of a height change. The same may hold for the page's `focus()` calls; none was seen to do it.
- Closing a block editor, the table toolbar and the caret under the formatting palette were run in headless Chromium with a height change in the same frame and without: they rest at the same place, so they are unchanged.

## Blast radius

- **2**: several features or shared code; revert is possible but needs checks or follow-ups.

Grade: 2. The scroll anchoring of the preview is shared by many features; a plain `git revert` restores the previous behaviour.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: **UNVERIFIED:** provisional
- [ ] Review
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
