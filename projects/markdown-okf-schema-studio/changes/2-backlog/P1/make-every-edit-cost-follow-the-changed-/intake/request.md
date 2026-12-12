# Make every edit cost follow the changed block, not the whole document

Make every edit cost follow the changed block, not the whole document (P1, the structural performance change).

Priority: P1. Owner decision 2026-12-12: this item is run by the owner, outside batch-14, with the model antigravity/gemini-4-neon (the owner's yes to a model outside the usual role list, for this item only).

## Why

The performance study CR-592 (accepted 2026-12-11, `4-batch/3-done/592-performance-analysis/04-study-report.md`, measured on c0d08b2f) found that on a large document every edit (save a comment, commit a block, type in the source editor) renders, parses and compares the WHOLE page: at 2 MB the page is 8.5 MB of HTML, parsed by parse5 with source locations, serialised again, morphed, and its comment highlights placed again over the whole page. The cost grows with the document, not with the change.

Batch-14 cut the three worst symptoms one by one and none reaches its target:

| Journey | Limit | Before (study) | After batch-14 | Change |
|---|---|---|---|---|
| block commit, reload of the whole page | no reload | reloaded in 3/3 launches | 0 reloads | CR-600 (#691) |
| keystroke in the source editor to the preview | 100 ms | 500 kB 874.6 ms, 2 MB 2791.7 ms | 500 kB 799.8 ms, 2 MB 2572.3 ms | CR-601 (#693) |
| save a comment to the highlight | 500 ms | 500 kB 1580 ms (3 rounds) | 500 kB 875.1 ms, 2 MB 4110.6 ms | CR-602 (#695) |

Known gaps the batch-14 Drivers left, each a cause to remove here:
- CR-601: the frontmatter refresh still parses the whole recorded page about three times per render cycle (about 29 % of the host's profiled time at 2 MB, parse5 among the hottest functions); with the JAR PlantUML engine a page with diagrams has no description, so each keystroke still parses the new page once through the fallback; the sanitiser priming passes, the JAR engine and the baseline diff still parse.
- CR-602: the thread-only path is skipped when the stage has included files or diagnostics (gate in `src/session/features/threadChanges.ts`) and every campaign document has included files; a whole-list selection, a raw HTML table selection, an orphan move, a delete next to a list, quote or code block, and a stage with a diagnostic on or below the first changed line still render as before; undo/redo of a comment action and the inline thread chips render as before; reply, resolve, reopen and delete are not timed by the campaign.
- CR-602 and CR-601: the page's real render is not fingerprinted against the raw render used to place a create, beyond the conf-extensions guard.

Still over their limits after batch-14 (study figures, unless another change fixed them): open a block 230 ms (500 kB) and 1.3 s (2 MB), edit-mode toggle 176 ms and 0.7 s (up to 32 s after several commits, cause not profiled), block commit 0.87 s and 5.1 s (limit 500 ms), the Comment box 420 ms at 2 MB, first readable content 2.0 s at 2 MB (on its limit), complete with every diagram 11.1 s.

## The recommendation (what to change)

One idea, in steps that each have a before and after figure:

1. A per-block render cache on the host: render each top-level Markdown block (the source map already ties a block to its line range) once, keep its HTML keyed by its source text and its settings, and on an edit re-render only the blocks whose text changed. Build the page by joining cached block HTML. No parse of the whole page to plan a patch: the patch is the list of changed block ids with their new HTML.
2. A patch planned from blocks, not from the page: replace `contentPatch.analyze` on the whole page (`core/preview/contentPatch.ts`, parse5 with source locations of 8.5 MB, then serialise) by a block-level diff; sanitise a block when it is rendered, not the whole page again.
3. The page applies a patch per block (`contentMorph.replace` reading `outerHTML` of every incoming node becomes a compare by block hash) and places the comment highlights only inside the changed blocks.
4. Comments: save, reply, resolve, reopen and delete post only the thread data when only the comment block changed; remove the "has included files or diagnostics" gate by handling shifted include and diagnostic lines.
5. The page measures the blocks near the viewport only (`parseMappings` and `measureLineTops` in `page/features/scrollCore.ts`), the others when scrolled to: this alone is the largest part of opening a block and toggling edit mode.
6. Draw each diagram when it comes near the viewport, as links already do: complete-with-diagrams 11.1 s and the Comment box 420 ms at 2 MB.
7. Edit mode: fold in the restyle of the backlog item `edit-mode-restyle-after-a-live-update` (304383 elements restyled, `tableRowMove.refresh` rebuilds every handle), and profile the 14 to 32 s toggle after three commits before changing it.

Inbox items this one covers or folds in (close or fold them when this is specified): `make-a-page-patch-cost-follow-the-change`, `open-a-block-and-toggle-edit-mode-under-`, `draw-diagrams-when-they-come-near-the-vi`, `find-why-leaving-edit-mode-can-take-14-t`; and the batch-14 items CR-603 (measure only the blocks near the viewport) and CR-604 (edit-mode restyle after a live update), which are in the running batch: this item starts after they merge and takes what they leave.

## Wanted

- Every journey of the study's table at or under its limit at 500 kB, and at 2 MB the journeys the study marks over their limit at least halved, with the figures measured before and after on the same machine by `just perf-campaign` (CR-593) under the study's load rule. Where a target cannot be reached by one step, the specification states the figure and the step that moves it.
- A stop rule per step: a step that does not move its figure by the margin the specification names is reported, not merged as done.
- The behaviours of comments, diagrams, includes, math and edit mode do not change: equality of the final page with a full render is proven by a test over a corpus of documents (every block kind, includes, diagnostics, math, comments), in Chromium and in the web host.
- Several change requests are fine: the specification may split the steps into an ordered series, each merged alone, steps 1 to 3 first.

## Constraints

- The constitution and the project guidelines apply as for every change (requirements update, writing skill if a rendered syntax changes, `just preflight`).
- Run with antigravity/gemini-4-neon: the specification must be written so that each step is checkable by a command, with no judgment left to the coder (figures, test names, files).
