## Summary

On a long document, turning edit mode on and opening a block made the page read and rebuild the handles of every table, list and block, even those far off screen. The handles that take no room (table row and column handles, list item handles, insertion bars) are now built for the blocks near the viewport, and opening a block no longer reads the whole page. Nothing here claims a speed or memory figure: none was measured (see Known gaps).

## Deliverables

```mermaid
flowchart LR
  T[Edit mode on] --> Z[handleZone: blocks near the viewport]
  S[Scroll / content change] --> Z
  K[First Tab outside an open editor] --> A[Build the rest, once]
  Z --> H[Table, list and insert-point handles]
  A --> H
```

| | Before | After |
| --- | --- | --- |
| Edit mode on | Handles of every block built | Handles of the blocks near the viewport |
| Edit mode off | Handles removed | Handles removed (the ones built so far) |
| Block open | Reads every mapped block of the page several times | Reads the block and its neighbours |
| Tab order | One list of handles | Same list, recorded before the change and kept green |

## Changes

- New `src/page/features/handleZone.ts` builds handles for the blocks in the measured zone of `blockLayout` and keeps them until their block changes; `src/page/modules/elementsWithin.ts` supports it.
- `applyEditMode` no longer calls the page-wide table, list and insert-point refreshes; blank-line blocks stay placed for the whole page.
- The open path of a block (`blockEditor.ts`, `mappedBlocks.ts`, `blockSelectionView.ts`) looks at the block and its neighbours instead of calling `topLevelMappedBlocks()` page-wide; the selection anchor is remembered lazily. The footnote case keeps the line-order neighbours of today.
- Export removes the handle attributes (`src/core/export/exportContent.ts`).
- SwRS EDIT-134 to EDIT-136 (`proposed`), EDIT-020 and StRS EDIT-007 amended.

## Impacts

No visual change. Handles, their order and their keyboard reach are the ones of today.

## Blast radius

Grade: **2**. The edit handles are shared code used by threads, content patches and the frontmatter editor; the equality tests against a full render cover them. Revert is a plain `git revert`.

## Known gaps

- No figure: no `just perf-campaign` run was made for this change, so no speed or memory gain is claimed. To measure later: `just perf-campaign --document 500k,2m,diagrams` before and after, with the stop rule of the specification.
- Turning edit mode off drops the handles built so far instead of hiding them by CSS; the cost follows the handles built, not the document.
- The first Tab press builds every handle once, so a keyboard user pays the full cost once.
- On a page with a footnote, each block reads its neighbours page-wide, as before, so no saving applies there.
- `syncLinkFollowHints`, `setFrontmatterEditCells`, `markWideTables` and `blankLines.refresh` stay page-wide.
- The step that explains the 14 to 32 s edit-mode exit and the diagram step were not run (they need profiles on the campaign machine).

## Test plan

- [ ] New or changed tests (they fail on the previous code): `test/page/editHandlesNearViewportInChromium.test.ts` (counters red on the previous code; Tab-order and edit-off tests are guards)
- [ ] Requirements: SwRS EDIT-134 to EDIT-136 added, EDIT-020 amended, markers in code and tests, `just requirements-update`
- [ ] Changelog: one `perf:` line, no figure
- [ ] Local gates: unit 7428 tests, 0 fail; check:limits, boundaries, markers pass; okfreq validate pass
- [ ] Review
- [ ] CI green
