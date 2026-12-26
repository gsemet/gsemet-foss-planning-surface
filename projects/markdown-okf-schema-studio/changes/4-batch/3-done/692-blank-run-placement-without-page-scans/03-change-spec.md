# Place blank-line runs after a render without page-wide scans

## Goal

In edit mode, each blank line beyond the separator shows as a "Blank line" block. On a document with many of them inside lists, quotes, admonitions or cards, placing these blocks reads the whole page again for each run. After this change, one placement reads the page a fixed number of times, whatever the number of runs and of blocks.

The writer sees no other difference: every blank-line block is in the same container, at the same place and in the same order, on every document.

## Is it worth a change? Yes: the count grows with the runs

A *run* is one range of blank lines of the host's list. A *page scan* is one `document.querySelectorAll(MAPPINGS_SELECTOR)`, followed by a check of every mapped element. `topLevelMappedBlocks` and `mappedChildren` (`src/page/features/mappedBlocks.ts`) each do one per call.

Counted on 2026-12-25 at `main` `ac9561e8`, with `harness.counters.mappedBlockQueries` of `test/page/runtimeHarness.ts`. Each run is in a container of its own.

| Where the runs are | One placement, 5 runs | One placement, 50 runs | Whole content render, 5 runs | Whole content render, 50 runs |
| --- | --- | --- | --- | --- |
| top level | 1 | 1 | 5 | 5 |
| quote, or admonition | 6 | 51 | 20 | 155 |
| list item, or between two items | 11 | 101 | 35 | 305 |
| card | 11 | 101 | 35 | 305 |
| list inside an admonition | 16 | 151 | 50 | 455 |

- The count grows with the runs and with the depth of their containers. 500 more top-level paragraphs do not change it, but they make each scan longer.
- A run of three lines costs the same as a run of one: a run is located once.
- A whole content render places the runs three times. Two of its scans are not from the placement: they are there with no run at all.
- These are counts, not times. No time was measured.

## The scans today

All in `src/page/features/`:

| Place | Scans |
| --- | --- |
| `refresh`, `blankLines.ts` | one per placement (`topLevelMappedBlocks`) |
| `chainOf`, `blankRunHosts.ts` | one per container that holds the run, at each level |
| `heldHost`, `blankRunHosts.ts` | one more for a run between two items of a list |
| `placeInHost`, `blankRunHosts.ts` | one more for a run in a card |
| `place`, `blankLines.ts` | for a run with no block above it, `propertiesSection()` looks for the front matter section: one `querySelector`, which goes through the whole page when there is none (50 such runs: 50 lookups) |

The runs are not placed again after every render. `untouchedBy` (`blankLines.ts`) skips the placement when a patch changed nothing near a run. The placement runs when edit mode turns on, when the whole content is replaced, when a patch touches a run or its neighbours, and when a section or a dropdown opens or closes.

## What changes

This change starts after `edit-mode-click-and-keys-without-page-scans` (CR-685, short name `page-scans`) is merged. That change adds to `mappedBlocks.ts` a read that gives the top-level blocks and the children of every mapped block from one page scan. This one reuses it and adds no second read of the same kind.

The names and signatures are the coder's choice, provided the results stay the same and the evidence below holds.

- **`refresh` (`blankLines.ts`)** makes that one read, in place of its call of `topLevelMappedBlocks`, and gives it to `locateRun` and `placeInHost` for every run. The run of an open blank-line editor that a render detached uses the same read.
- **`chainOf`, `heldHost` and `placeInHost` (`blankRunHosts.ts`)** take the children of a container from that read and no longer call `mappedChildren`.
- **`place` (`blankLines.ts`)** looks for the front matter section at most once per placement.

These rules stay:

- The read is made only when a placement is needed: the early returns of `refresh` (edit mode off, no run, `untouchedBy`) still read no block list.
- The read lives for one placement. Nothing is kept from one `refresh` to the next, because a patch replaces the elements. Placing the blocks does not make the read stale: blank-line blocks and the editor frame are not mapped blocks.
- The rules that choose the container, the anchor and the runs that show nothing do not change.

## Tests

One counted test, with no clock, in `test/page/runtimeBlankLinesContainers.test.ts` or a file of its own. It uses `harness.counters.mappedBlockQueries`, as the counted tests of `page-scans` do.

It runs the same action on a small page and on a page with several times more runs and more blocks. It asserts that:

- the number of page scans is the same on both, and at least one was counted;
- every run has its block, in the expected container and in line order.

It covers:

1. a content render (`patchMessage`) that places the runs again, with runs in a quote, an admonition, a list item, between two items, in a card, and in a list inside an admonition;
2. edit mode turned on, on the same pages;
3. runs with no block above them on a page with no front matter: the number of lookups of `[data-okf-properties]` is the same on both pages. `mappedBlockQueries` does not count these lookups, so the test counts them itself.

The test fails on the code before this change.

No existing assertion changes. The tests of `SwRS-MDOKFSTUDIO-EDIT-049` and `-EDIT-051` stay as they are.

## Requirement

`SwRS-MDOKFSTUDIO-EDIT-049` ("Edit mode shows each blank line as a blank-line block") is `proposed`, so no owner approval is needed. It gets one boundary scenario, with the next free number at the time of the change: the number of page scans of a placement does not grow with the number of runs or of blocks. The new test carries `@tests_req` for it, and `@implements_req` markers move with their code. Run `just requirements-update` and add a dated entry to `requirements/tiers/log.md`.

## Commit, changelog, documentation

- Commit type `perf`, with no scope: scopes are for `fix` and `feat` only.
- One `perf:` line under `## Unreleased` in `CHANGELOG.md`, with the counts before and after and the CR reference with the short name `blank-run-scans`. It claims no time.
- No syntax, setting, command, message or style changes, so the writing skill, `docs/cfm/` and the user documentation stay as they are.

## Out of scope

- Reading less than the page: one page scan per placement remains, and it still grows with the document.
- The number of placements in one render (three for a whole content render).
- The loops of `locateRun` over the top-level blocks (`aboveOf`, `belowOf`, `nearestMapped`, `holds`). They go through the list already read, once or more per run, so that work still grows with the runs times the blocks. The pull request names it as not done.
- `lineOf`, which looks inside one unmapped child of a container, not at the page.
- The other callers of `mappedChildren`.

## Evidence

- **C1**: The counted test is red on the code before this change and green at the head. Both outputs show the counts at the two sizes, for each of the three cases.
- **C2**: The same test shows every run in its expected container and in line order, at both sizes.
- **C3**: The table of "Is it worth a change?" is counted again at the head: one page scan per placement in every row, and the same count for 5 and 50 runs in a whole content render. The pull request gives the counts before and after.
- **C4**: `blankRunHosts.ts` no longer calls `mappedChildren`, and the change adds no second read beside the one of `page-scans`, as the code shows.
- **C5**: With no run, with edit mode off, and after a patch that `untouchedBy` accepts, `refresh` makes no page scan, as the code or a count shows.
- **C6**: The existing tests of the page pass and the diff changes none of their assertions.
- **C7**: The new test reads no clock and sets no time limit, as reading its code shows.
- **C8**: `SwRS-MDOKFSTUDIO-EDIT-049` holds the new scenario, linked to its test, and `just requirements-lint` passes.
- **C9**: `just check` passes on the rebased head before the push, and the CI of the pull request is green at the pushed head.

## Questions for the Chief of Staff

None blocks the work. One proposal: the loops of `locateRun` (see "Out of scope") could be an inbox item of their own, to be measured first.
