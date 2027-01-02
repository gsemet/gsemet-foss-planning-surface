# A freshly edited visible diagram can wait behind earlier batches in the diagram queue

Owner's words (2026-12-19): note the two secondary points of the PR #706 analysis in P1 for the next batch.

Source: read-only analysis of the closed PR #706 (2026-12-19), on main's code. In `src/page/modules/diagramQueue.ts`, `drain()` still takes `batches[0]` first. Two suspicions, unverified:
1. A diagram that the user has just edited and that is visible can wait behind earlier, offscreen batches, so its redraw is late.
2. A throwing `beforeTurn()` could cause a retry loop.

Wanted: reproduce each with a unit test of the queue (and, for the first, a measure in a real window on a document with many diagrams: time between an edit of a visible diagram and its redraw). If confirmed, fix: visible and just-edited diagrams go first, a failing `beforeTurn` is dropped or bounded. Every behaviour change touches an SwRS (check DIAG-003 and the neighbouring diagram requirements). Figures stay measured, "one run" when they are.
