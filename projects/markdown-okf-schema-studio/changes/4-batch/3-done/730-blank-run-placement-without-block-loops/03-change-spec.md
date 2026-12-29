# Place blank-line blocks without searching every block for each run

## Goal

On a large document with extra blank lines, turning edit mode on, or editing next to an extra blank line, no longer freezes the preview for seconds. Every "Blank line" block stays in the same container, at the same place and in the same order.

## The measure: the loops are visible, so the change is made

A *run* is one range of blank lines of the host's list. Measured on 2026-12-27 on Windows 11, in headless Chromium, on the real page built by `buildPage` (`test/page/chromiumPage.ts`), with page code identical to `main` `1b846272`. The documents are generated paragraphs and headings, with one-line runs at the top level. Each time is the median of 3 loads, from the action to the page drawn, with no profiler. This is not a VS Code window.

| Top-level blocks | Size | Runs | Edit mode turned on | One-word edit next to a run |
| --- | --- | --- | --- | --- |
| 5,000 | 1 MB | 0 | 0.2 s | 0.1 s (no run to be near) |
| 5,000 | 1 MB | 50 | 0.6 s | 1.1 s |
| 5,000 | 1 MB | 250 | 2.0 s | 5.6 s |
| 5,000 | 1 MB | 1,000 | 7.5 s | 21.7 s |
| 10,000 | 2 MB | 500 | 7.5 s | 19.9 s |

A CPU profile of the 5,000-block, 1,000-run document puts about 98 % of the toggle and 99 % of the edit in `locateRun`. The edit costs about three times the toggle; `refresh` can run up to three times for one patch, as a comment of `blankLines.ts` says.

Step 1 of the intake is therefore done, and the item does not close on the measure.

To measure again:

- The document has a heading every 20 blocks; the other blocks are paragraphs of about 200 characters. One extra blank line follows a block every 100, 20 or 5 blocks.
- The page has the shipped measured zone (`zoneMarginViewports` 1).
- The toggle is a click on `[data-sphinx-preview-edit-toggle]`.
- The edit is a `previewContentPatch` with the delta of `planContentPatchDelta`: one word added to a paragraph followed by a run, in the middle of the document.
- The script runs with `node --import ./scripts/register-myst-patches.mjs`, after `just compile`.

## Where the time goes

All in `src/page/features/blankRunHosts.ts`. For each run, `locateRun` goes through all top-level blocks, reading their attributes from the page each time:

- the search of the block that holds the run (`isBody` and `holds`);
- `nearestMapped`, twice, called by `footnoteHost` or by `heldHost`;
- `aboveOf` and `belowOf`, for a run that no block and no footnote holds.

Two parts of the intake's idea already exist: `readBlockTree` (`mappedBlocks.ts`) returns the top-level blocks sorted by line, and its map from parent to children is already shared by all the runs of a placement.

## What changes

- **One preparation per placement.** `refresh` (`src/page/features/blankLines.ts`) prepares the top-level blocks once, after `readBlockTree`: for each block, what the rules read (its line and end line, whether it is in the body, whether it is the properties section). It gives this to `locateRun` for every run, the run of an open blank-line editor included.
- **Bisecting by line.** `locateRun`, `nearestMapped`, `aboveOf` and `belowOf` find their block by bisecting the prepared blocks, not by going through them all.

Names and signatures are the coder's choice.

These rules stay:

- Ties between blocks on the same line resolve as today: the last one in the list above a run, the first one below it.
- The holder is still the first block of the list that holds the run, also when the ranges of blocks overlap. Bisecting on the first line alone does not guarantee this, so the search must handle overlaps.
- With no body block above a run, the properties section is still the one returned.
- A footnote's blocks count for `nearestMapped`, and not for the holder, `aboveOf` or `belowOf`.
- The preparation lives for one placement. Nothing is kept for the next one, because a patch replaces the elements.
- The early returns of `refresh` (edit mode off, no run, `untouchedBy`) prepare nothing.

## Tests

1. **Counted, no clock**, beside the `EDIT-049#S8` tests of `test/page/runtimeBlankLinesContainers.test.ts`: the reads of the attributes of the top-level blocks during one placement, on a page and on one with 4 times the runs and 4 times the blocks. The large page makes at most 5 times the reads of the small one. The old code makes about 16 times as many, so the test fails on it.
2. **Same result as before**: generated lists of blocks and runs, from a fixed seed, compared with a plain copy of the old search kept in the test. They include blocks on the same line, overlapping ranges, footnote blocks, a properties section, folded blocks, and runs before the first and after the last block.

No existing assertion changes.

## Requirement

`SwRS-MDOKFSTUDIO-EDIT-049` is `proposed`, so no owner approval is needed. It gets one boundary scenario, with the next free number: the work of a placement does not grow with the number of runs times the number of blocks. Both tests carry its `@tests_req`. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Commit and changelog

- Commit type `perf`, with no scope.
- One `perf:` line under `## Unreleased` in `CHANGELOG.md`, with the times before and after and where they were measured.
- No syntax, setting, command, message or style changes: the writing skill, `docs/cfm/` and the user documentation stay as they are.

## Out of scope

- The number of placements for one patch.
- Which patches place the runs again (`untouchedBy`).
- The search of the insertion bars in `place` (`blankLines.ts`), also once per run: about 0.1 s of the 28 s of the profiled edit.
- A new performance KPI or campaign document.

## Evidence

- **C1**: The counted test is red on the code before the change and green at the head; both outputs show the counts at the two sizes.
- **C2**: The comparison test passes at the head and covers every case listed in "Tests", point 2.
- **C3**: The table of "The measure" is measured again, before and after the change, on one machine and in the same way. The pull request gives both, and every row with runs is faster after. On the 2 MB row, a profile shows that `locateRun` is no longer the main cost of either action.
- **C4**: The existing page tests pass and the diff changes none of their assertions.
- **C5**: The new tests read no clock and set no time limit, as their code shows.
- **C6**: `SwRS-MDOKFSTUDIO-EDIT-049` holds the new scenario, linked to its tests, and `just requirements-lint` passes.
- **C7**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head.

## Questions for the Chief of Staff

None.
