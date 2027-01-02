# Answers

Short name: `page-scans`

Destination: running batch batch-16.
The owner (2026-12-25, Griller session "revue perf et sécurité"), verbatim, on the lot of corrections the review recommended (this item is one of them): "ok pour 2 , a griller tout de suite et mettre dans le batch"

No question to the owner: nothing here changes what the user sees.

Routine points (Griller):

1. Same result as today: the same block opens after the save, the same block or cell is selected after each key, included blocks and tables inside containers too (SwRS-MDOKFSTUDIO-EDIT-005, -EDIT-038, -TABLE-021 keep their tests unchanged).
2. Three places: `resumePendingBlockNavigation`, the key handler of the structural navigation (`describe`, `tableOf`, the two `syncSelectionModel` calls), and `movedBlockAtLine`.
3. One test per action that counts the page-wide queries and fails on the old code; the count does not grow with the number of blocks. No test depends on the clock.
4. A measure in a real window on a large document, before and after, in the pull request: click another block with an editor open, and an arrow key in edit mode. It joins the performance campaign only if the campaign still ends in 45 minutes (CR-662); else it stays a one-time measure of the pull request and the pull request says so.
5. The link with the edit freezes of the 2026-12-11 report is an assumption: the pull request says whether the measure confirms it.

Spec critic: not due (page code, same behaviour, counted tests).

Griller (2026-12-25), on the specification:

- Reviewed against the five points: nothing dropped. Added by the writer and kept: `movedBlockAtLine` gets its own counted test and a scenario in `SwRS-MDOKFSTUDIO-EDIT-024`; the two new times join the campaign as detailed figures, not KPIs.
- The writer's proposal: the repeated page scans of `src/page/features/blankRunHosts.ts` stay out of this change and are filed as the inbox item `blank-run-placement-without-page-scans`, not grilled, with no destination.

