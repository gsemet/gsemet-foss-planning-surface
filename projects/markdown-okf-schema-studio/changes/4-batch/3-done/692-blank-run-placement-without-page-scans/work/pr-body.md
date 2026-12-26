## Summary

In edit mode, each extra blank line shows as a "Blank line" block. When many of them sit inside lists, quotes, admonitions or cards, placing these blocks read the whole page again for each group of blank lines. One placement now reads all the blocks of the page once, however many groups there are.

## Deliverables

A *page scan* is one pass over every block of the page that maps to a source line. Page scans with the blank lines in one kind of place at a time; each cell reads "with 5 groups / with 50 groups" (counts, not times; no time was measured; counted before at 83f57f8 and after at ae49ff1):

| Where the blank lines are | One placement, before | One placement, after | Whole content render, before | Whole content render, after |
| --- | --- | --- | --- | --- |
| top level | 1 / 1 | 1 / 1 | 5 / 5 | 5 / 5 |
| quote, or admonition | 6 / 51 | 1 / 1 | 20 / 155 | 5 / 5 |
| list item, or between two items | 11 / 101 | 1 / 1 | 35 / 305 | 5 / 5 |
| card | 11 / 101 | 1 / 1 | 35 / 305 | 5 / 5 |
| list inside an admonition | 16 / 151 | 1 / 1 | 50 / 455 | 5 / 5 |

## Changes

- `src/page/features/blankLines.ts`: one read of the block tree per placement, shared by every group of blank lines, and the front matter section is looked up at most once.
- `src/page/features/blankRunHosts.ts`: the children of a container come from that read instead of a new page scan each time.
- `test/page/runtimeBlankLinesContainers.test.ts`: three counted tests, on a small and a larger page, with no clock.
- Requirement `SwRS-MDOKFSTUDIO-EDIT-049` gets one scenario for this behaviour.

## Impacts

No visual change: every "Blank line" block is in the same container, at the same place and in the same order; only the number of page reads changes. Compared before (83f57f8) and after (ae49ff1) in a real Chromium, the blank-line blocks are on the same lines and in the same places.

Known gaps:

- One page scan per placement remains, and it still grows with the document. A whole content render still places the blocks three times.
- The loops that find the neighbours of each group among the top-level blocks still grow with the number of groups times the number of blocks.

## Blast radius

The change is local to the placement of blank-line blocks in edit mode; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code): red at 83f57f8, green at ae49ff1
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates, before the restack: `just check` passed at ae49ff1
- [x] Review: approved, committed as ae49ff1; the restack approved and verified at 51eae1e
- [x] CI green at 51eae1e

🤖 Generated with [Claude Code](https://claude.com/claude-code)
