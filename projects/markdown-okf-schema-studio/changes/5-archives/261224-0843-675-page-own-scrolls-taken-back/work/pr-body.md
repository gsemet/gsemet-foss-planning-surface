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
    Note over S: before: the page goes back to where it was before the action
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
- Three other scrolls were run in headless Chromium with a height change in the same frame and without, and are unchanged because they rest at the same place (each scrolls by a distance read on the live layout): closing a block editor (the text stays within 0.4 px), the table toolbar (toolbar and selected cell stay in the window, within 0.4 px of the control) and the caret under the formatting palette (same place as the control, within 0.4 px).

## Known gaps

- `just preflight` has not passed in a single run on the Windows machine used, although the CI jobs of its static and security stages pass at `7441aa3`.

## Blast radius

- **2**: several features or shared code; revert is possible but needs checks or follow-ups.

Grade: 2. The scroll anchoring of the preview is shared by many features; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code). On the previous code, the three new headless Chromium tests fail (folded section: page stays at the top; heading at 118 px instead of 82 px; next match: page goes back), and the extended find test fails in a real VS Code window. The new Chromium file passes 10 runs of 10, 6 to 8 s per run; the script that runs it (`test:breakout`) went from 130 s to 133 s.
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates, before the restack (at `6cb2f62`): `just preflight` was run twice on this Windows machine and failed both times. In the second run every stage passed, the security scan included, except 1 unit test of 8252 (a commenting test that timed out); its file passes alone, 22 of 22, in 2 runs. The first run also failed 3 unit tests, which pass alone, and the security scan, which passed when run alone. Earlier local `just check` runs failed too, on timing or load tests, on faults since fixed, or on a local Node shim. **UNVERIFIED:** `just preflight` has not passed in a single run on this machine.
- [x] Review: approved at `6cb2f62`, and the restack at `7441aa3`
- [x] CI green at `7441aa3`: pull request checks, verified at that head. The full run with real VS Code windows passed before the restack (at `6cb2f62`) and was not run again

🤖 Generated with [Claude Code](https://claude.com/claude-code)
