## Summary

In edit mode, the page shows insert points ("+" bars between blocks) and handles only for the blocks near the view. When the reader scrolled a little and then turned edit mode on, they were built for the earlier scroll position. After an edit was undone, they were built for the current one, so the page was not the one a fresh load gives. The difference was out of view. It kept nine edit equality tests (edit, undo, compare with a fresh load) marked as to-do.

## Deliverables

Edit mode now builds the bars and handles around the position the page is at when the reader turns it on, as after an undo.

```ts
// Measured while the mode is still off: the zone's listener builds nothing,
// so the build that follows is the only one.
if (enabled && buildHandles) rt.scroll.measure();
state.editMode = enabled;
```

The nine edit equality cases of the review comments page pass and count, and so do the nine of the testing page.

## Changes

- `src/page/features/editMode.ts`: the zone near the view is measured when the reader turns edit mode on.
- `test/host-web/editEqualityInChromium.test.ts`: the cases of the two shipped documents are no longer to-dos. The comparison itself is unchanged.
- `test/page/editHandlesNearViewportInChromium.test.ts`: a new test for edit mode turned on after a scroll.
- Requirements and their log follow.

## Impacts

No visual change: the bars that were missing are below the view. The page does not move, and the handles are still built once per toggle.

Time to turn edit mode on, medians of 30 runs each, base and this change interleaved on one machine: 47 ms and 45 ms (1,000 blocks, top), 45 ms and 42 ms (1,000 blocks, scrolled), 211 ms and 208 ms (4,000 blocks, top), 279 ms and 281 ms (4,000 blocks, scrolled).

## Blast radius

Grade: 1. One added measure when edit mode is turned on; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- No changelog line and a `refactor` commit: the reader sees no difference.
- The limit given first under Known gaps (bars out of view after a scroll of less than one viewport with edit mode on) is accepted and not fixed here.

## Known gaps

- A page where edit mode was turned on, then scrolled by less than one viewport, can still gain bars out of view at the next edit.
- The view is measured just before edit mode applies. Where edit mode makes the page taller, a page may keep some extra bars out of view. This is read from the code and was not reproduced.
- Some edit equality tests sometimes show a code span coloured differently from a fresh page. It happens on the base too. Under load, one code block rendering test also got a code block without its colour. The cause is not established, and this change does not fix it.

## Test plan

- [x] New or changed tests (they fail on the previous code): the new page test and the nine review comments cases fail on the base
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates at `11fe5be`: `just check` did not pass on a machine at full CPU load: one release test and two unit tests failed (8514 other unit tests passed), and each of the three passes when run alone. The other steps passed. `just ci-equality 4` and `just requirements-lint` passed on `2ad9205` with this change not yet committed.
- [x] Review: approved, committed as `11fe5be`
- [x] Evidence: before at `2ad9205`, after at `11fe5be`
- [x] Verified at `11fe5be`
- [x] CI green at `11fe5be`

🤖 Generated with [Claude Code](https://claude.com/claude-code)
