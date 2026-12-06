# CR-543: why one saved comment restyles about 24,000 elements (SwRS-MDOKFSTUDIO-REVIEW-223)

2026-12-03. Head 8a9df92f plus the uncommitted change; origin/main is also 8a9df92f.
`<CR>` is the CR folder; paths under `src/` are in the CR's worktree.

## Verdict

- The red point is real: today the whole save restyles 24,341 elements (edit mode off), 28,733 (edit mode on).
- The limit of 100 **can be met with edit mode off**: 74 (patch then post), 57 (post then patch), with five changes.
- It is **not met with edit mode on**: about 3,200 with the five changes, about 1,700 with a sixth.
- Most of the cost is not the change's own: on origin/main a one-word edit already restyles 8,652 and
  adding one paragraph 18,433. The change makes a comment save a document edit that adds lines.
- The five and six changes were measured as in-memory prototypes. No project test was run against them.

## Reproduce

From the worktree, after the build that `just check` makes (`out/` present):

    PROBE_TMP=<scratch folder> BASE=<built export of origin/main with a node_modules link> bash <CR>/work/debugger/figures.sh

Without `BASE` the origin/main part is skipped. Its output is `<CR>/evidence/restyle-figures.txt`.
One case: `fnm exec -- node --import ./scripts/register-myst-patches.mjs <CR>/work/debugger/probe.cjs "$PWD" <scenario> [prototypes] [--steps] [--why]`
(`PROBE_VARIANTS_FILE=<CR>/work/debugger/variants.cjs`, `PROBE_EDIT=1` for edit mode).
`blockdiff.cjs <root> save|addline|word` lists the blocks the content patch rebuilds, and why.
The probe plays the real messages (host render and `planContentPatch`, `previewContentPatch`,
`previewComments`) on the perf547 document and counts Chromium `UpdateLayoutTree` elements until at rest.

## The save today, step by step (edit mode off, total 24,366 with a style flush after each step)

| Step | Elements |
|---|---|
| Save click and result (box closes) | 6 |
| Content patch: swap of the top-level blocks | 3,010 |
| `markWideTables` on the rebuilt cells | 606 |
| `widthMode.update` | 3,711 |
| Rest of `initializeContent` (heading fold, threads placed again, status) | 272 |
| Layout pass after the patch (width measure again) | 5,507 |
| Second layout pass | 5,507 |
| Thread post: highlight wrappers and badges | 232 |
| Layout pass that the post triggers (width measure again) | 5,515 |

So the "about 5,700 for posting the threads after the patch" of the Coder's report is 232 for the
highlights and 5,515 for one more width measure. The hidden marker `div`s and the highlights are cheap
by themselves.

## Causes and places to fix

1. **Every block below the edit is rebuilt.** `src/page/modules/contentMorph.ts:44-49`:
   `SOURCE_POSITION_ATTRIBUTES` lacks `data-end-line` (every block), `data-okf-marker-line` (table rows)
   and the other line attributes, so they stay in the block key. A save adds 6 lines: **110 of 116**
   top-level blocks are rebuilt (`blockdiff.cjs`, same on origin/main for an added paragraph). With
   `data-end-line` alone excluded, 24 (21 tables by `data-okf-marker-line`); with all excluded, 3
   (the hidden marker and blank-run `div`s). Pre-existing.
   Fix: add `data-end-line`, `data-okf-marker-line`, `data-okf-marker-end-line`, `data-okf-line`,
   `data-okf-end-line`, `data-okf-label-line`, `data-okf-definition-line`, `data-okf-footnote-line`,
   `data-okf-frontmatter-end-line`, `data-myst-checkbox-line`, `data-myst-radio-line`.
   Condition: this makes `copyPositions` carry most of the line numbers, and it stops where the child
   counts differ (line 129), so a block the page added elements to could keep stale numbers, and an
   edit would then write at the wrong line. 0 stale attributes on perf547 (both modes), but perf547
   does not hold every construct: needs tests (checkbox, radio, footnote, definition list, properties).

2. **Kept blocks are detached and attached again.** `contentMorph.ts:195`,
   `container.replaceChildren(...nodes)`: about 3,100 elements even for an identical patch. Pre-existing.
   Fix: remove the dropped nodes, then `insertBefore` only new or moved ones (`IN_PLACE`, `probe.cjs:94-100`).
   The Coder's experiment showed no gain because cause 1 still rebuilt the blocks and cause 3 dominated.

3. **Every layout pass measures every wide candidate again.** `src/page/modules/widthMode.ts:231-374`:
   `measureWide` releases all breakouts, measures and applies them (about 2,670 + 2,740), and runs in
   `initializeContent` and again from `stabilizeLayout` (`scrollCore.ts:470`, content `ResizeObserver`
   at 653): about 5,500 per run, 4 runs per save. Pre-existing.
   Fix: a wrapper keeps its verdict (the existing `held` set) while it is the same node, its content
   did not change and the geometry did not.
   Condition: the prototype's key (text, image widths, row handles, column and pane width) is only a
   stand-in. A real one must also cover diagram and image drawing, chips, disclosures, tabs, fonts,
   zoom, theme and the TOC column. A first prototype without the row handles and widths kept the
   read-mode breakout in edit mode (75px for 39px) and shifted all 22 tables.

4. **The change's new first-block rule.** `src/core/preview/styles/contentLayoutStyles.ts:17`
   (`> :nth-child(1 of :where(:not(markers)))`, SwRS-MDOKFSTUDIO-REVIEW-226): each top-level insert
   restyles about 180 siblings: 659 instead of 74 with the other four applied. **Added by this change.**
   Fix: no structural selector; for example the renderer stamps an attribute on the first visible block.
   The 74 was measured with the rule removed, not with that replacement. A sibling-combinator rewrite
   is not enough (243 and 176).

5. **Style rules keyed on a line attribute.** `src/core/preview/styles/editModeStyles.ts:19,153,165,193`
   use `[data-sphinx-source-line]`: writing the new line on each moved block restyles it (385 instead of
   74 with the other four). Writing `data-line` and the other line attributes costs nothing. Pre-existing.
   Fix: select on `[data-sphinx-source-file]`, which is set with it (`html-sanitizer.ts:520-521`,
   `sphinx/preview_source_mapping.py:143`) and does not change.

6. **Edit mode only: the hover rules for the insert-point buttons.** `editModeStyles.ts:153,165,193`,
   `[...]:hover + .sphinx-preview-insert-point button`: inserting any block puts an invalidation on
   the content element for every `button.sphinx-preview-move` (about 471, three times per save).
   Switching the sibling form off: 3,182 to 1,672. Pre-existing.
   Fix: set a state attribute on the insert point from script and select on it. Only the removal was
   measured, which loses the hover reveal.

**Edit mode residue, about 1,700 (not solved):** `tableRowMove.refresh` (`tableRowMove.ts:545-599`)
removes and rebuilds the handle layer on every patch (about 680), and `position()` (511-535) then writes
the style of about 570 handle buttons. Reaching 100 needs handles kept for unchanged tables, or made
only for the hovered table. That is a redesign of the row and column move; not prototyped. Pre-existing.

## Results

Edit mode off:

| Case | Today | Five changes (1-5) | origin/main today |
|---|---|---|---|
| Save, patch then post | 24,341 | **74** | n/a (the document is not written) |
| Save, post then patch | 24,197 | **57** | n/a |
| Identical patch | 8,677 | 20 | 8,653 |
| One-word edit | 8,676 | 23 | 8,652 |
| One paragraph added | 18,453 | 37 | 18,433 |
| The shipped test (thread post only) | 9 | 9 | |

Edit mode on:

| Case | Today | Five | Six | origin/main today |
|---|---|---|---|---|
| Save, patch then post | 28,733 | 3,182 | 1,672 | n/a |
| Save, post then patch | 28,607 | 2,978 | 1,990 | n/a |
| One-word edit | 10,876 | 1,860 | 1,366 | 10,555 |
| One paragraph added | 21,659 | 1,876 | 1,378 | 21,361 |

Each of the five is needed (save, patch then post, one left out): without 1: 7,032; without 2: 3,185;
without 3: 16,611; without 4: 659; without 5: 385. Alone, none comes near: the best is cause 3, 7,555.
Dropping `if (afresh) placements.update([])` (`commentThreads.ts`) is not needed (72 instead of 74).

Live update with the five changes: the final content, every element and attribute, is the same as today
for the save and edit cases in both modes, except one transient `data-sphinx-preview-edit-hover` on a
table header in two edit-mode cases (the cell now stays under a still pointer, so no new `mouseover`
fires). This compares one document; it is not a test run. Kept blocks also keep focus, which today is lost.

Pre-existing against added: the one-word and added-paragraph costs are within 25 of origin/main with
edit mode off, and about 320 above it with edit mode on. What the change adds to a save is that the
save now goes through the content patch at all, plus cause 4.

## The 150 ms post can arrive before the content patch (proven)

`COMMENTS_DEBOUNCE_MS = 150` (`src/session/features/comments.ts:90`) against a 40 ms render debounce
(`sessionFactory.ts:121`) plus a render of about 80-125 ms here: a race. `post()` reads the **new**
document text (`currentDocumentText`) but stamps the message with the **old** render (`preview.stage`),
so the page accepts it. In the probe the new thread then has no highlight and one badge until the patch
(`"afterEarlyPost":{"mark":0,"badge":1,"orphan":0}`). The end state is right: `rendering.ts:340` and
`previewReady` (607-609, which clears `posted`) post again. The order changes the cost very little.

Suggested fix: in `comments.post()`, post nothing when the document's current version differs from
`stage.activeDocumentRevision`; the end of the render and `previewReady` post anyway. Not tested.
Check the case where the render of the new version fails or yields no patch, or the threads would wait.

## The shipped test

`test/page/commentRestyle.test.ts` passes (8 elements) because it plays only the thread post, anchored
in the old content. Whatever is decided, it does not show what a reader's save costs. If the changes
are taken, it must send `previewContentPatch` for the written text, then `previewComments`.

## Wording of SwRS-MDOKFSTUDIO-REVIEW-223

A. If changes 1-5 are made: the limit holds with edit mode off only.

> When a reader saves one comment on a large document with edit mode off, the page SHALL recompute the
> style of at most 100 elements from the Save click until the highlight of the new comment is drawn.
>
> Known issue: with edit mode on the limit does not hold (about 3,200 elements on the generated review
> document in Chromium, 2026-12-03; about 1,700 if the insert-point hover rules are also changed),
> mostly the table row and column handles, which every content patch rebuilds.

B. If they are not made in this CR (1, 2, 3 and 5 change how every live update works): limit only what
the test plays, retitle it (a save does not restyle "few elements"), and say what a save costs.

> When the page receives the thread list that holds a new comment, it SHALL recompute the style of at
> most 100 elements until the highlight of that comment is drawn.
>
> Known issue: saving a comment writes it into the document, so the page also replaces the changed
> content in place (SwRS-MDOKFSTUDIO-LIFE-069), and the limit does not count that: the whole save
> restyles about 24,000 elements with edit mode off and 28,700 with it on (generated review document,
> Chromium, 2026-12-03). The cost is that of any content update: before this change a one-word edit
> already restyled about 8,700 elements and an added paragraph about 18,400.

B states the truth but gives up the guarantee for the action the requirement is named after.
Which of A or B is a scope decision, not mine.

## Not covered

- Element counts only: no timing, no real VS Code window.
- One document (perf547), one viewport (670x800), one comment creation. Reply, resolve and delete were
  not measured, nor SwRS-MDOKFSTUDIO-REVIEW-224, nor any project test with a prototype applied.

## O-100 final measurement at 82e1868 (2026-12-04)

PASS in all six cells (edit off 75/74/77 elements; edit on fewer elements than origin/main's word edit, time without write 1.04/1.02/1.07 times
it, Margin git / Auto no git / Auto git). Quiet machine (busy share 0.07 to 0.45, every row kept). Table, write-step parts and raw rows:
`evidence/final-o100-82e1868-figures.txt`. Commands: as `o94.md`, 6 repetitions, cases a,c; ratios by `ratio.cjs <label> <rows.jsonl>`.
