# Diagnosis 2: comment-create at 8f988a7 vs main abe058dd

## Answer
The 2086 vs 58 restyled elements is REAL and caused by the PR's surgical chunk delta
(`src/core/preview/contentPatchDelta.ts` + `ContentMorph.applyDelta` in `src/page/modules/contentMorph.ts`,
called from `src/page/features/contentPatch.ts`). It is not a root custom property, a class toggle or a
content-visibility change. The +20% comment-create median of CI is NOT reproduced locally (head is faster
here), so it is a small real cost amplified by the CI runner (software rendering, 2 cores) plus noise;
a reader on a normal machine does not feel it in the perf document.

## Cause
Creating a comment changes one source chunk. The host now sends a `delta`, not the whole `contentHtml`.
`planContentPatchDelta` keeps whole untouched chunks (prefix/suffix) and puts every changed CHUNK in
`replaceHtml` (chunk = about 180 source lines, `TARGET_CHUNK_LINES` in `src/core/render/incrementalRender.ts`).
`applyDelta` removes all top-level elements of the changed chunk and inserts the freshly parsed ones.
On main, `ContentMorph.replace` keyed every top-level BLOCK, so only the 1 to 3 blocks that really changed
were rebuilt (58 elements). On the perf-547 document one chunk is dense tables (TD, STRONG, CODE), about
1900 to 2100 elements, all rebuilt: detached, re-attached, restyled, re-laid-out.

Proof (Chromium trace with the invalidationTracking category, window "restyle-0": click on Save to end mark):
- head: one `UpdateLayoutTree` of 29.2 ms for 1449 elements, plus 392 (5.6 ms) and 44; LayoutInvalidationTracking
  "Removed from layout" 1186 #text, 320 TD, 272 STRONG, 272 CODE, 72 LI, 72 TR, 44 P ..., every stack
  `applyDelta:113 < c:60 < E:60` (preview.js); "Node was inserted into tree" from `applyDelta` too.
  `ScheduleStyleInvalidationTracking` TD 128 times, changedAttribute `data-sphinx-short-cell`: that is
  `markWideTables` on the new tables (expected consequence, not a second cause).
- base: biggest pass 131 elements (VS Code editor lines), the preview frame passes sum to 58; nothing removed
  from layout by the morph beyond MARK, CODE, STRONG of the one changed block.
- Excluded by experiment (dbg-head with the base file, same numbers 1910, 2589, 1695): `firstClearance.ts`
  (its root custom-property writes are NOT the cause). Reverting `contentPatch.ts` makes the scenario fail
  ("no new highlight after Save"): the host sends a delta without `contentHtml`, so the page cannot take it.
- `stickyHeadings`, `alignedFloat`, `firstBlockMark`, `widthMode`, `commentPlacements`/`commentThreads`: read
  in the diff, they only write less (guards), none touches the geometry of the content.

## Local measurement (narrowest: one window launch of the perf-547 scenario, one at a time, light load)
Command, from a checkout with `npm run compile && npm run bundle` done:
`STUDIO_VSCODE_EXECUTABLE="C:/Users/<me>/AppData/Local/Programs/Microsoft VS Code/Code.exe" node out/test/integration/run-tests.js --perf-only --launch 1`
(about 90 s). abe058dd = `git archive` export under work/scratch/dbg-base, 8f988a7e = work/scratch/dbg-head
(node_modules junction; no worktree created, the card forbids it). Logs: work/scratch/dbg-*-run1.log, dbg-*-rep-*.log.

| run | restyled elements (3 creations) | comment-create samples 1..8 median |
|---|---|---|
| base launch 1 | 62, 57, 58 | 439 385 378 419 369 291 345 345: about 378 |
| head launch 1 | 1910, 2589, 1695 | 453 341 409 250 272 287 308 288: about 308 |
| base launch 2 (x2) | 62, 57, 58 | about 392 and 355 |
| head launch 2 (x2) | 1910, 2625/2589, 1695 | about 275 and 273 |

Other KPIs locally (launch 2, medians): drag text/cells 1.78/2.14 (base) vs 1.83/2.23 (head), release
text/cells 1.79/1.72 vs 1.95/1.86, selectionRelease 10.65 vs 9.9. The CI figures 3.2-5.1 ms vs 2.0-2.6 ms for
drag/release and reanchorThreads 2.03/10.6 vs 1.74/8.44 are NOT reproduced: no code of the PR touches the
drag or the re-anchoring path in a way that the diff shows; they come from the two CI runs (two days apart,
different runner load). Unproven on CI itself; only a re-run of the perf job on both heads can settle it.

## Why CI is slower while local is faster
Head saves parsing and hashing the whole document (the PR's purpose), which dominates on a fast machine;
the rebuild of one dense chunk (29 ms style + layout on this machine) is the cost the CI runner pays more for
(xvfb software compositing). 364.9 - 303.9 = 61 ms is the order of 2x the local 29 ms style pass plus layout and
paint. Consistent, not proven on the runner.

## What a reader feels
- Real loss, not a metric artefact: after a comment is created (or any edit inside a chunk) every block of that
  chunk is rebuilt, where main kept the unchanged ones. What is lost is the page state of those blocks
  (a drawn diagram in the chunk is re-queued, table scroll, text selection inside, anything the page wrote on
  them). The time is one style pass, tens of ms on a dense chunk, nothing visible on prose.
- Worst case is one chunk of dense markup, bounded by the chunk size (180 lines), not by the document.

## Smallest fix (not done)
Page side, in `applyDelta` (contentMorph.ts): do not remove the whole middle range blindly. Describe the
incoming `replaceHtml` children (`describe`), plan them against the recorded keys of the old middle elements with
`planKeyedMorph` (the code of `replace` already does this for a full container), keep the matching old nodes
(`copyPositions` when `recorded.position` differs) and insert only the others, then rebuild `hostElements` the
same way as `replace`. That makes a comment creation rebuild the 1 to 3 changed blocks again (about 58 elements)
and keeps the PR's gain (no parse of the unchanged chunks, small IPC). Cost: hashing the elements of the changed
chunk(s) only. Alternative with no code: accept it, and say in the PR body that comment-create may cost one chunk
rebuild (CI median +20%, restyle 2086), then set the KPI tolerance to cover it. A test of the fix:
`commentCreateRestyledElements` back to about 60 on the perf-547 scenario (local command above), and a unit test
of `applyDelta` that keeps an unchanged element of the middle range (same node identity).

## Files
Probes: work/debugger/inval.cjs, inval2.cjs (trace readers). Traces (96 MB, not kept elsewhere): work/scratch/trace-head.json,
trace-base.json. Evidence copy: evidence/613-restyle-probe.txt.
