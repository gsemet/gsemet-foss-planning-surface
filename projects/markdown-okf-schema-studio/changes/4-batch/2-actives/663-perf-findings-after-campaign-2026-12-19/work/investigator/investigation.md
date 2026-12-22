# CR-663 investigation (code at `b25bc32e`)

Change, box: `RawCopyTree` stops numbering the content up front; `edge()` reads outward from the two ends.
Change, Save: profile first; then reuse by text what the host computes twice, and re-plan fewer threads.
Questions for the user: none (spec Q1-Q5 keep their recommendations unless the Chief of Staff says otherwise).
- R1 The base moved after the spec and the report: comment placement was reworked.
- R2 The campaign's 400 threads are in a comments file, not in the Markdown.
- R3 `rawCopyTreeCost.test.ts` would pass without testing anything.
- R4 The box gate (more than 10 % lower) is not proven by a profile yet.
- R5 Line numbers are part of what the page plans a thread from.
- R6 A new cache in the placement path can return a stale page or cost much memory.
- R7 CR-662 changes the campaign used as evidence here.

## Files and entry points

Paths are relative to the repository root. Line numbers are at `b25bc32e`.

### Compose box

- `src/page/modules/commentCompose.ts`: `open()` (l.490), `readSelection` (l.185), `selectionOf` (l.229-238,
  its comment to correct), `showBox` (`beforeOpen` closes the thread popover).
- `src/page/modules/selectionBetween.ts`: builds `new RawCopyTree(...)` and calls `edge()` twice. It can stay as is.
- `src/core/mapping/rawCopyTree.ts` (`SwRS-MDOKFSTUDIO-EDIT-059`): the constructor visits every node and fills
  `order`, `last`, `texts`. Only `key`, `toText`, `mappedBeyond` and `atExtreme` read them. The other
  methods already walk ancestors or one subtree.
- `src/page/features/rawCopy.ts`: the `domTree` adapter and the copy event, the other user of the class.
  `src/page/modules/textRetarget.ts` (l.269): the other user of `selectionBetween`.
- The lazy version must keep document-order (preorder) meaning: an inline atomic element comes before its
  inner texts; an end takes the last text before the point, a start the first after it; chrome is inherited
  from ancestors below the content, the footnote back link included.
- `domTree.children` copies `childNodes` on each call, and the content element has thousands of children.
  Sibling accessors on the adapter avoid that; they also change the adapters in
  `test/core/mapping/rawCopyFrames.ts` and `rawCopyTreeCost.test.ts`.

### Save

- Page: `commentCompose.ts` `submit` posts `previewCommentCreate`.
- Host: `src/session/features/comments.ts` `handleCreate` (l.660) calls `planNewThread`; then
  `documentComments.ts` `editDocument` (claim by `classifyCreate`, write); then
  `threadChanges.ts` `ThreadChangeController` (`threadsFor`, post `previewThreadChange`).
- `src/core/comments/inFilePlacement.ts` `planNewThread`, all on the whole document: `topLevelBlocks`
  (a full MyST parse, not cached), `plainPage(source)` and `plainPage(after)` (markdown-it renders, not held),
  `readThreadSource(after)` (a full parse), `renderMyst` of `after`, `comparable()` over both pages.
- `src/core/comments/inFileSource.ts`: for each thread in the Markdown with inline markers, `textBetween`
  calls `scanSource` and `findThreadComments` over the whole source on every uncached read.
- Page: `src/page/features/threadChange.ts` `applyThreadChange` (renumbers every line-bearing element, then
  `commentThreads.setThreads`); `src/page/modules/commentPlanMemory.ts`.

### Actions on existing threads

The first action on a comments-file thread goes through `inFileMove.ts`, which calls `planNewThread`, so a
fix there is shared with Save. Reply, Resolve and Delete then use `changeThread`.

## Risks

### R1 The base moved after the spec and the report

The spec read `66d7ea18`; the report is dated 2026-12-20. Since then `57267628` added `sameOtherThreads`
to each placement attempt, and `5dc59291` reworked `inFilePlacement.ts`, `inFileSource.ts`,
`rawCopyTree.ts` and `selectionBetween.ts`. Take the "before" figures and profile on `b25bc32e`, never
from the report.

### R2 The campaign threads are in a comments file

`test/probe/perfComplexDocument.ts` writes its threads to `report.comments.json`. A launch puts only a few
threads in the Markdown (its Saves, and those an action moves there). So the campaign hardly exercises the per-thread work on threads
stored in the Markdown (`textBetween`, `sameOtherThreads`), and a fix can pass the gate without helping a
document that has hundreds of them. Add one such case to the split of step 1 and report it in the PR.

### R3 The existing cost test

`test/core/mapping/rawCopyTreeCost.test.ts` counts probes made by the constructor only. A lazy
constructor makes none, and `deep - shallow <= 75` then holds for any code. It must call `edge()` and
assert that the count is not zero.

### R4 The box figure

The variants (227, 180, 146, 113 ms, element count falling) fit a cost that grows with the page, but no
profile of the box was taken. The click also does `selection.toString()`, two `getBoundingClientRect`
reads, the append, placement and focus on a page of 62,000 elements. Profile before writing the lazy tree.
100 ms may stay out of reach (the `comments` variant is at 113 ms).

### R5 Line numbers in the plan

`signatureOf` (`commentPlanMemory.ts` l.73) holds `thread.anchor`, so each Save that adds lines plans again
every thread below. Its readers are l.316 and l.373 of the same file. The values derived from the lines:
`Entry.lines`, `hitBy` (line delta) and the order of the threads. Dropping the lines from the signature
is safe only if the plan still equals a full plan (see `test/page/modules/commentThreadsUpdate.test.ts`).

### R6 Reuse in the placement path

The "after" of one Save is the "before" of the next, so holding `plainPage` or the top-level blocks by
text is the small gain to look for. A held render depends on the context as well as the text (`pageKey`);
each entry is megabytes; `classifyCreate` reuses `rendered`. The first Save of a session gets no gain.

### R7 The campaign changes in the same batch

CR-662 reworks the campaign. Run "before" and "after" with the same campaign code (state its commit), and
never while another session measures on the machine.

## Questions only the user can answer

None.

## Evidence plan

Kind: performance, with no visible change. No screenshot or image.

1. Profile on `b25bc32e`:
   `just perf-campaign --document 2m,500k --journey comment,thread --launches 3 --profile`. Split Save into
   host before the post, page apply and the rest, and the box into the selection read and the rest, with
   temporary timing marks removed before the commit. The split goes in the PR body.
2. Work counts, one test per fix, failing on the base and passing at the head, both outputs shown: nodes
   read for a selection in one paragraph do not grow with the number of other blocks; for Save, the work
   counted for each part fixed (parses, renders, threads planned). No assertion on milliseconds.
3. Equality: the same `selectionBetween` results on base and head (paragraphs, lists, tables, admonitions,
   inline code and math, beside chrome, after a triple click, both ends of the document). Run the new
   equality tests on the base too.
4. Unchanged existing tests of REVIEW-014, REVIEW-049, REVIEW-076 and EDIT-059, the Chromium ones included.
5. Campaign before and after, without `--profile`, clean tree, idle machine:
   `just perf-campaign --document 2m,500k --journey comment,thread --launches 3`. Both `summary.md` tables
   side by side (median and p95, load per launch), with the conditions of the spec's "Evidence".
6. `just check`, `just preflight`, CI green with the visual jobs, `perf` job green with `heavy=true`.

Cannot be shown: figures on macOS, Linux or another machine (the campaign is proven on Windows only), and
the gain on a document with hundreds of threads in the Markdown unless the case of R2 is measured.
