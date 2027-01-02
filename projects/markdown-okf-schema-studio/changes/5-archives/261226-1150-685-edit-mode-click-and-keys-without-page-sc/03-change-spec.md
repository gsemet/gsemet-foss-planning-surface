# Edit mode: bounded page scans on a block click and on each key

## Goal

In edit mode on a large document, clicking another block while an editor is open, and pressing an arrow key, Enter or Escape with no editor open, no longer read the whole page once per block. Each action reads it a fixed number of times, whatever the size of the document.

The writer sees no other difference: the same block opens, and the same block or cell is selected.

## The scans today

Read at `main` `ab2b3c5a`; not measured. A *page scan* is one `document.querySelectorAll(MAPPINGS_SELECTOR)`, followed by a check of every mapped element. `topLevelMappedBlocks`, `selectableBlocks` and `mappedChildren` (`src/page/features/mappedBlocks.ts`) each do one per call.

| Place, in `src/page/features/` | When it runs | Scans today |
| --- | --- | --- |
| `resumePendingBlockNavigation`, `editMode.ts` | the render after a save that must open another block: a click on it, an arrow at the edge of the text box, Tab past the last table cell | one per block passed before the target; when no block of the line has the expected tag, the walk starts again |
| `handleKey`, `structuralNavigationView.ts` | each plain arrow, Enter or Escape with no editor open | one per top-level block that is not a table: `documentNode` calls `describe`, which calls `tableOf` at once |
| `selectTopLevel`, then `selectBlocksNow`, `blockSelectionView.ts` | the same key, when the structural cursor moves | two, one `syncSelectionModel` each |
| `movedBlockAtLine`, `blockMoves.ts` | the end, the refusal or the second try of a move of a block inside an admonition | one per block of each level walked |

## What changes

The names and the form of any new helper are the coder's choice, provided the results stay the same and the evidence below holds.

### One read for a whole walk (`mappedBlocks.ts`)

Add a read that gives the top-level blocks and the children of every mapped block from one page scan. It must agree with today's functions:

- the same valid elements (`isValid`);
- the parent of a block is its nearest valid mapped ancestor;
- top-level blocks and children are sorted by source line, and blocks of the same line stay in page order.

It lives for one action only. A content patch replaces the elements, so nothing is kept from one key or one render to the next. `mappedBlocks.ts` keeps no state, as its header says. A new method of `MappedBlocks` is declared in `pageRuntimeFeatures.ts`.

### Open the block after the save (`editMode.ts`)

`resumePendingBlockNavigation` walks that one read, for both the first search and the fallback. These rules stay:

- top-level blocks first, then level by level;
- `pending.blockId` decides when it is set, else the source line;
- the block of the pending tag wins over an earlier block of the same line; without one, the first block of the line opens.

### Keys (`structuralNavigationView.ts`, `blockSelectionView.ts`)

- `describe` finds the table of a block only when the model asks for its `grid` or its `children`, so a key looks at the blocks on its path. The children come from the one read.
- A block is still a table when it is a `TABLE`, or when it has no mapped child and holds a `table`.
- `selectTopLevel` reads the blocks once and gives them to the selection, instead of one `syncSelectionModel` there and another in `selectBlocksNow`. The other callers of `selectBlocksNow` keep their result. `stepSelection` (plain Up and Down between top-level blocks) makes the same two calls: it may use the same path, and its count is already fixed.
- Correct the comment above `describe` if it no longer matches the code.

### Moved blocks (`blockMoves.ts`)

`movedBlockAtLine(line, true)` walks the one read. It still skips the top-level blocks and returns the first block of the line at the outermost level. `movedBlockAtLine(line, false)` does not change.

## Tests

One test per action, with no clock. Each one:

- runs the action on a small page and on a page several times larger, and asserts that the number of page scans is the same on both;
- fails on the code before this change;
- asserts the result too (the block opened, or the block or cell selected), and that at least one scan was counted.

Use `harness.counters.mappedBlockQueries` of `test/page/runtimeHarness.ts`, which already counts these queries; `test/page/runtimeBlockLayout.test.ts` shows its use. Count from just before the action to its end. The pages hold no blank-line run inside a container (see "Out of scope").

1. **Click another block with an editor open.** The count covers the render that opens the target. Cases: a late top-level target; a target inside a container; a target whose tag changed, so the fallback opens it; a target that no longer exists, so nothing opens. The larger page has more top-level blocks and more nested blocks.
2. **A key with no editor open.** Cases: Right into a container, Right into a table, an arrow from cell to cell, Up or Down among inner blocks, Up or Down between top-level blocks, Escape back up, Enter on an inner block.
3. **A move of a block inside an admonition.** The count covers the render that ends the move.

Add one comparison of the new read with `topLevelMappedBlocks` and `mappedChildren`, for every block of a page that holds nested containers, blocks of the same line, blocks out of line order and an element of another document.

No existing assertion changes. That includes the tests of `SwRS-MDOKFSTUDIO-EDIT-005`, `-EDIT-038` and `-TABLE-021`. The new tests may go in a file of their own.

## Measure in a real window

Measure two times in a real VS Code window on the 2 MB mixed document of `just perf-campaign`, on the commit before this change and on the head, on the same idle machine:

- from the click on another block, with an editor open on changed text, to the editor of that block;
- from an arrow key in edit mode, with no editor open, to the new selection shown.

The pull request gives both, before and after, with the median and the number of samples. No limit is set and no test depends on them.

Add them to the campaign (`test/integration/perfComplex.ts`, `perfCampaignReport.ts`) only if `just perf-campaign` and `just perf-kpi`, with no argument, still end in 45 minutes together, and the campaign finishes every launch in its 38-minute budget with a sample for every KPI. On 2026-12-23 the two commands took about 29 minutes 30 seconds together. If they join:

- they run after the existing steps of a journey, so today's KPIs are measured as before;
- they are figures of the detailed tables, not KPIs: a KPI needs a repeat margin measured by two campaigns;
- "Performance campaign" in `CONTRIBUTING.md` describes them.

Otherwise they stay a one-time measure, the measuring code is not committed, and the pull request says so.

The link with the edit freezes of the 2026-12-11 report (`docs/performance/2026-12-11-performance-analysis.md`) is an assumption. The pull request says whether the measure confirms it.

## Requirements

These three requirements are `proposed`, so no owner approval is needed. Each gets one boundary scenario, with the next free number at the time of the change, saying that the number of page scans does not grow with the number of blocks:

- `SwRS-MDOKFSTUDIO-EDIT-005`: the block clicked while an editor is open opens after the save;
- `SwRS-MDOKFSTUDIO-EDIT-038`: a structural key;
- `SwRS-MDOKFSTUDIO-EDIT-024`: a moved block inside an admonition is found again.

The new tests carry `@tests_req` for these scenarios, and `@implements_req` markers move with their code. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Commit, changelog, documentation

- Commit type `perf`, with no scope: scopes are for `fix` and `feat` only.
- One `perf:` line under `## Unreleased` in `CHANGELOG.md`, with the before and after figures of the real window and the CR reference with the short name `page-scans`. It does not claim to fix the freezes unless the measure shows it.
- No syntax, setting, command, message or style changes, so the writing skill, `docs/cfm/` and the user documentation stay as they are.

## Out of scope

- Reading less than the page: a fixed number of page scans remains, and each still grows with the document.
- The other work of a save and its render (host render, content patch, handles).
- `src/page/features/blankRunHosts.ts`: `chainOf`, `heldHost` and `placeInHost` call `mappedChildren` for the containers of each blank-line run when the runs are placed again after a render. This can also run after a click that saves. It was found while writing this specification, not measured; the pull request names it as not done.
- `finishMoveRefusal` in `blockMoves.ts`: one scan per ancestor of the refused block. It grows with the nesting, not with the number of blocks.

## Evidence

- **C1**: The test of the click with an editor open is red on the code before this change and green at the head. Both outputs show the scans counted at the two sizes, for each case.
- **C2**: The same for the test of the keys.
- **C3**: The same for the test of the move inside an admonition.
- **C4**: No new test reads a clock or sets a time limit, as reading their code shows.
- **C5**: The comparison of the new read with today's two functions is green, and its page holds the four kinds of block listed in "Tests".
- **C6**: `selectTopLevel` leads to one read of the selectable blocks instead of two, as the code and the count of a structural key show.
- **C7**: The existing tests of the page pass and the diff changes none of their assertions.
- **C8**: The pull request gives the two real-window times before and after, with the document, the two commits, the machine, the medians and the number of samples.
- **C9**: The pull request says whether the two measures joined the campaign. If they did, it gives the total time of the two commands and shows that every launch finished and every KPI has a sample. If not, it says that the measure was made once.
- **C10**: The pull request says whether the measure confirms the link with the freezes of the 2026-12-11 report, and names the scans of `blankRunHosts.ts` as not done.
- **C11**: The three requirements hold their new scenario, linked to its test, and `just requirements-lint` passes.
- **C12**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head.

## Questions for the Chief of Staff

None blocks the work. One proposal: file the scans of `blankRunHosts.ts` as an inbox item of their own, since `02-answers.md` limits this change to three places.
