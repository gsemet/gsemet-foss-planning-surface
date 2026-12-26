# CR-685 page-scans: tests (C1 to C7)

Test file: `test/page/runtimeBoundedPageScans.test.ts`, run with `node --test` on the compiled file.
A page scan is one `document.querySelectorAll` of the mapped blocks, counted by the fake page of the
tests. "Small" adds 3 groups to the default blocks (one admonition with two paragraphs and one
top-level paragraph each), "large" adds 18.

"Before" is the new test file on the unchanged `src/` of commit 0a076aa7. "After" is the same file
with the change. In the "before" run every case fails on the scan counts only: the assertions on the
result (what opened, what is selected) run first and pass.

## C1: click on another block with changed text, counted over the render that follows

| Case | Before: small / large | Before | After: small / large | After |
| --- | --- | --- | --- | --- |
| the render that follows a click on a late top-level block | 14 / 44 | fail | 6 / 6 | pass |
| the render that follows a click on a block inside a container | 20 / 80 | fail | 6 / 6 | pass |
| the render that follows a click on a block whose tag the render changed | 30 / 120 | fail | 6 / 6 | pass |
| the render that follows a click on a block the render no longer holds | 33 / 153 | fail | 4 / 4 | pass |

## C2: one key with no editor open

| Case | Before: small / large | Before | After: small / large | After |
| --- | --- | --- | --- | --- |
| a key with no editor open: Right into a container | 16 / 46 | fail | 2 / 2 | pass |
| a key with no editor open: Right into a table | 13 / 43 | fail | 2 / 2 | pass |
| a key with no editor open: an arrow from cell to cell | 13 / 43 | fail | 2 / 2 | pass |
| a key with no editor open: Down among inner blocks | 16 / 46 | fail | 2 / 2 | pass |
| a key with no editor open: Down between top-level blocks | 13 / 43 | fail | 2 / 2 | pass |
| a key with no editor open: Escape back up | 16 / 46 | fail | 2 / 2 | pass |
| a key with no editor open: Enter on an inner block | 16 / 46 | fail | 3 / 3 | pass |

## C3: move of a block inside an admonition, counted over the render that ends the move

| Case | Before: small / large | Before | After: small / large | After |
| --- | --- | --- | --- | --- |
| the render that ends a move inside an admonition | 16 / 46 | fail | 6 / 6 | pass |

## C4: no test reads a clock

The new file holds no use of `Date`, `performance`, timers or durations: it compares counts.

## C5: the one read agrees with the reads it replaces

`one read of the block tree gives the top-level blocks and children the page helpers give`: before the change fail (`readBlockTree` does not exist), after it pass.
The page of the test holds nested containers, blocks of the same line, blocks out of line order and
elements of another document; it compares the top-level blocks, the selectable blocks and the
children of every element.

## C6: selectTopLevel reads the blocks once

`selectTopLevel` passes the blocks it read to the selection instead of reading them again. A key that
moves the selection makes 2 page scans in the "After" column of C2: one for the block tree, one for
the selection.

## C7: existing page tests

`node scripts/node-test.mjs unit "out/test/page/**/*.test.js"`: 3420 tests, 3420 passed, 0 failed,
0 skipped, with the change (run again on the final `src/`, the new tests included). No existing test
file under `test/page/` is changed.
