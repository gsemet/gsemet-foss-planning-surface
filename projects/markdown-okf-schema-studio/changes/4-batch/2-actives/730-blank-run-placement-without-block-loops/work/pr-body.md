## Summary

On a large document with extra blank lines, turning edit mode on, or editing next to an extra blank line, froze the preview for seconds: for every run of blank lines, the placement of the "Blank line" blocks went through every top-level block of the page. The blocks now go to the same places without that search.

## Deliverables

```mermaid
flowchart LR
  R["refresh"] --> T["readBlockTree"]
  T --> P["prepareRunBlocks: once per placement"]
  P --> L["locateRun, for each run: bisect by line"]
```

Times on generated documents, medians of 3 loads of the real preview page in headless Chromium (not a VS Code window), on one Windows 11 machine:

| Top-level blocks | Size | Runs | Edit mode on: before, after | One-word edit: before, after |
| --- | --- | --- | --- | --- |
| 5,000 | 1 MB | 0 | 0.06 s, 0.05 s | 0.02 s, 0.03 s |
| 5,000 | 1 MB | 50 | 0.49 s, 0.08 s | 1.45 s, 0.09 s |
| 5,000 | 1 MB | 250 | 1.60 s, 0.10 s | 5.44 s, 0.11 s |
| 5,000 | 1 MB | 1,000 | 6.73 s, 0.15 s | 19.22 s, 0.23 s |
| 10,000 | 2 MB | 500 | 6.08 s, 0.18 s | 20.31 s, 0.22 s |

In a CPU profile of the 2 MB document, the share of busy time under `locateRun` goes from 97.9% to 0.4% when edit mode is turned on, and from 98.7% to 0.5% for the edit.

## Changes

- `refresh` (`src/page/features/blankLines.ts`) prepares the top-level blocks once, after it reads the block tree, and gives them to the placement of every run.
- `src/page/features/blankRunHosts.ts`: the holder, the block above, the block below and the nearest block that has source lines are found by bisecting the prepared blocks by line. Overlapping ranges still give the first block of the list that holds the run.

## Impacts

No visual change: the blank-line blocks are in the same containers, at the same places and in the same order. Large documents with many extra blank lines respond much faster in edit mode.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Only the search for the place of each "Blank line" block in the preview page changes.

## Test plan

- [x] New or changed tests (they fail on the previous code): a counted test of the block reads, with no clock (15.1 times the reads for a 4 times larger page before, 4.0 times after; red on the code before the change), and a seeded comparison of the new search with a copy of the old one (a same-result check; it cannot compile on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed on the same source tree as 5719cf5
- [x] Review: approved; at 5719cf5 (carried over a clean rebase)
- [x] CI green at 5719cf5 (the real VS Code jobs do not run on a pull request)

## Internal references

CR-730 (batch-16).
