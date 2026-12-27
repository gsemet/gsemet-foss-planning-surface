# Intent

Source: `intake/request.md` (performance and security review of 2026-12-25). The owner wants it in batch-16, before release 1.19.0.

## Why

In edit mode, placing the blank-line blocks searches every top-level block again for each run of blank lines. The work grows with the runs times the blocks. CR-692 removed the page scans of this placement and left these loops.

## What

1. Measure first, on a document with many runs and many top-level blocks, whether the loops show in the edit-mode toggle or in a patch.
2. If they do, prepare the blocks once per refresh and find the neighbours of a run by bisecting on the line. If they do not, close the item with the measure.

## Behaviour

Nothing the user sees changes, except the time: each blank-line block stays in the same place and the same order.
