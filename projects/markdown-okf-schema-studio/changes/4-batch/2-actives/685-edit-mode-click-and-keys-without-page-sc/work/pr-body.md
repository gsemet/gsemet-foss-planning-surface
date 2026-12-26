## Summary

In edit mode on a large document, an arrow key with no editor open, or a click on another block while an editor was open, read the whole page once per block. Both now read it a fixed number of times, whatever the size of the document, and open or select the same block or cell as before.

## Deliverables

Median times in a real VS Code window on a 2 MB mixed document, on a loaded machine, more loaded for "after" than for "before" (see Known gaps):

| Action | Before | After | Samples (before / after) |
| --- | --- | --- | --- |
| Click on another block, a changed editor open, to that block's editor (save and render included) | 11.3 s | 2.1 s | 6 / 9 |
| Arrow key in edit mode, no editor open, to the new selection | 60 s | 132 ms | 8 / 12 |

Before is commit `0a076aa7`, timed in short launches; after is that commit with this change's `src/` (stable patch id `82133a01`), timed in the full performance campaign. Document: the `2m` document of `just perf-campaign`, 2,026,526 bytes, 15,415 lines. Machine: AMD Ryzen 7 7800X3D, 31 GB, Windows 11, VS Code 1.151.1.

```mermaid
flowchart LR
  A["click then save<br/>(editMode)"] --> R["readBlockTree<br/>(mappedBlocks)"]
  K["arrow, Enter, Escape<br/>(structuralNavigationView)"] --> R
  M["moved block in an admonition<br/>(blockMoves)"] --> R
  R --> S["one page scan:<br/>top-level blocks and children"]
```

## Changes

- `mappedBlocks.ts`: `readBlockTree` gives the top-level blocks and the children of every mapped block from one page scan. It is kept for one action only.
- `editMode.ts`: the block to open after a save is searched in that read.
- `structuralNavigationView.ts`, `blockSelectionView.ts`: a key looks for tables only on its path, and the selection reads the blocks once instead of twice.
- `blockMoves.ts`: a moved block inside an admonition is found again in that read.
- The performance campaign times the two actions after the steps it already had, as figures of its detailed tables, not KPIs.

## Impacts

No visual change: the same blocks open and are selected. Only the time changes.

## Blast radius

Grade: **2**. Shared code of edit mode (block click, structural keys, block moves); no data or format changes. A revert restores the previous behaviour.

## Autonomous decisions

- The two real-window measures joined the performance campaign: with them, `just perf-campaign` and `just perf-kpi` took 33 min 25 s together (limit 45), every launch finished and every KPI had a sample.

## Known gaps

- The measures were not made on an idle machine: rendering and test runs of other work used it, with more load for the "after" launches than for the "before" ones. The two sides were also produced differently (short launches, full campaign).
- The link with the edit freezes of the 2026-12-11 performance report is not confirmed: that report times other actions.
- The repeated page scans of `blankRunHosts.ts`, which can also run after a click that saves, are not changed.
- A refused move still reads the page once per ancestor of the block (`finishMoveRefusal`).
- Enter and Escape were not timed in the real window; the page tests count their page reads.
- Each remaining read still grows with the size of the document.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-685 (page-scans).
