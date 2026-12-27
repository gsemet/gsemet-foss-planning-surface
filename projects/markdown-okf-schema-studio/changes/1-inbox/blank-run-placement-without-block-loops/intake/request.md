# Edit mode: blank-line placement without a loop per run

In edit mode, placing the blank-line blocks still searches every top-level block once per run of blank lines, so a refresh costs runs times blocks.

Source: the performance and security review of 2026-12-25 (Griller session). The owner, 2026-12-27: filed in P1, not grilled yet. Every anchor below was read at the review and its code was still present on `main` `9bdf633c` (2026-12-27); the line numbers date from the review, so the grill rechecks them first.

## What the review read

- Each run does linear searches over all top-level blocks: `locateRun` (`src/page/features/blankRunHosts.ts`, near line 213, called from `src/page/features/blankLines.ts`), `nearestMapped` twice, `aboveOf` and `belowOf`.
- Trigger: the edit-mode toggle, a whole patch, a heading fold, any `details` toggle, or a delta that touches a run.
- CR-692 (merged, "edit mode places blank-line blocks with fewer page reads") removed the page scans of this placement. Its spec-writer reported these loops as what remains, and left them out of its scope.

## What is not known

- The time this costs. Nothing was timed, and the review rated it medium to low. Whether it contributes to the edit-mode toggle figures at 2 MB is not proven.

## Wanted

1. First a measure on a document with many runs of blank lines and many top-level blocks, that says whether these loops are visible in the edit-mode toggle or in a patch.
2. If they are: sort the blocks once per refresh and bisect by line, and reuse one parent-to-children map. If they are not, the item closes with the measure.
