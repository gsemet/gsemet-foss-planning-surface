# Place blank-line runs after a render without page-wide scans

Found by the spec-writer of `edit-mode-click-and-keys-without-page-scans` (short name `page-scans`) on 2026-12-25, by reading the code at `main` `ab2b3c5a`. Not measured. That change is limited to three other places and names this one as not done.

## Request

When the blank-line runs are placed again in their containers after a render, read the page a fixed number of times, whatever the number of runs and of blocks.

## What the code does today

In `src/page/features/blankRunHosts.ts`, `chainOf`, `heldHost` and `placeInHost` call `mappedChildren` (`src/page/features/mappedBlocks.ts`) for the containers of each blank-line run. Each call is one `querySelectorAll` over the whole page, a check of every mapped element and a sort. The cost grows with the number of runs times the size of the page. It runs after a render, so also after a click that saves in edit mode.

## To settle at the grill

- Whether it is worth a change: measure first on a large document with many blank-line runs inside containers (admonitions, lists, quotes).
- `page-scans` adds a read that gives the children of every block from one page scan; this item would reuse it, so it comes after `page-scans` is merged.
- Same result as today: every run in the same place.
