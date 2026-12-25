# Edit mode: click another block or press a key without page-wide scans

Source: performance and security review of 2026-12-23, checked again on `main` at `ab2b3c5a` (2026-12-25). Found by reading; not measured.

Two actions of edit mode scan the whole page once per block, so they grow with the square of the document. T = top-level blocks, N = mapped elements.

1. Click another block while an editor is open (also an arrow key at the edge of the text box, or Tab past the last table cell). The save is posted and the target opens on the render: `resumePendingBlockNavigation` (`src/page/features/editMode.ts:205-232`) walks the blocks breadth first and calls `mappedChildren(block)` for every block it rejects. Each call is a full-page query, a validation, a Set, `contains` and a sort over N (`src/page/features/mappedBlocks.ts:51-62`). A target that is the k-th top-level block costs k scans; a nested one at least T; a missing one 2 × N, because `find(false)` walks again.
2. Each arrow key, Enter or Escape with no editor open: `handleKey` (`src/page/features/structuralNavigationView.ts:151`) builds `documentNode()` first, and `describe` calls `tableOf` at once, which calls `mappedChildren(block)` for every top-level block that is not a table (lines 57-61, 72). The comment at line 68 says a key press walks one path; it does not. The same key then runs `syncSelectionModel` twice: two more page scans. Same family: `movedBlockAtLine` in `src/page/features/blockMoves.ts:179-188`.

The performance campaign does not see either: its typing journey commits with Ctrl+Enter. They may be the multi-second edit freezes of the 2026-12-11 report; that link is not proven.

Wanted: both actions cost a bounded number of page scans, whatever the size of the document, with the same result (same block opened, same selection). A test per action that counts the scans and fails on the old code, independent of the clock. A journey of the performance campaign or a KPI that clicks another block with an editor open and presses an arrow key in edit mode on a large document, with the measures before and after in the pull request.
