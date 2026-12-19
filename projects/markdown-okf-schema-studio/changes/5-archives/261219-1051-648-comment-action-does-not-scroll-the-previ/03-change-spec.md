# A comment action does not scroll the preview

Change CR for release 1.18.0, before the release. Rounds: 4. Source: the owner's word of 2026-12-19
(the performance problems bother him; fix before 1.18.0) and the advisor's design
`intake/perf-design.md`, problem 3 (CR 2 of its split).

## Goal

With the source editor beside the preview and scroll sync on, a Reply, Resolve, Reopen, Delete (or
the first action on a thread read from a comments file, which moves it into the document) must not
make the preview jump. Today the comment action adds lines to the document, the text editor beside
the preview reports a new visible range, and the preview follows it: the highlight and its popover
leave the viewport, with the popover's buttons. The performance probe's `thread` journey fails on
this ("Resolve button outside the viewport") and also measures the wrong thing for its first action.
After this CR the preview stays where the reader is, and the `thread` journey completes and reports
honest figures.

## What changes

### 3A. Comment edits set the own-edit guard (host)

- `src/session/features/documentComments.ts`, `editDocument` (today lines 189-225): around the
  `applyWrittenEdits(documents, current, planned.edits, { ownUndoStep: true })` call, set
  `preview.scroll.ownEditUntil = Infinity` just before the write, and
  `preview.scroll.ownEditUntil = Date.now() + OWN_EDIT_ECHO_MS` in a `finally` once the write has
  settled (applied, not applied, or thrown). `OWN_EDIT_ECHO_MS` (750 ms) is imported from
  `src/session/features/scrollSync.ts`, as `src/session/features/blockEdits.ts` does.
  - The guard is set only when an edit is written: the early returns (refusals, `DOCUMENT_CHANGED`,
    `planned.edits.length === 0`) leave `ownEditUntil` untouched.
  - The existing `finally` that calls `release?.()` (REVIEW-076 claim) keeps its behaviour; the
    order between the two in the `finally` must not change what REVIEW-076's tests check.
  - It follows the pattern of `blockEdits.ts:381-403` (EDIT-077, EDIT-132); the reading side,
    `syncEditorToPreview` in `scrollSync.ts:147-193`, is unchanged.
  - Every action that goes through `editDocument` is covered by this one change: create, reply,
    resolve, reopen, delete, move and retarget (`CommentsFeature.changeDocument`,
    `src/session/features/comments.ts:504-511`, is its only caller).
- Accepted behaviour (02-answers): a scroll of the editor by the user in the 750 ms after a comment
  action is not followed by the preview, the same as after a block edit today.
- Markers: `@implements_req` for the requirement chosen in Q1 at the guard in `editDocument`.
- Requirement: see Q1 at the end. Either variant ends with a scenario that says, in substance:
  GIVEN the text editor of the document beside the preview with scroll sync on, WHEN a comment
  action (reply, resolve, reopen, delete, move of a comments-file thread) is applied to the document
  and the text editor reports a new visible range, THEN the page posts no `sourceScroll` and does not
  move, from the start of the write until 750 ms after it settled; after that window an editor
  scroll reaches the page again.
- Test, beside `test/session/toolbarReq.requirements.test.ts` (the only test of the guard today), in
  that file or in a new session test file next to it: drive a real comment action through the
  session (for example `previewCommentReply` on an in-document thread, and the first action on a
  comments-file thread, as `test/session/codeTargetComments.test.ts` sends them), with a paired
  editor of the document visible and `scrollPreviewWithEditor` on; call
  `manager.scroll.syncEditorToPreview(editor)` during the write and just after it settles: no
  `sourceScroll` is posted. Once `ownEditUntil` is in the past, the same call posts one. The test
  sets no `ownEditUntil` by hand on the guarded path, and **it fails on today's code** (proved in the
  round by running it on the base before the fix, or by a reasoned note of why it fails there).
  It carries `@tests_req` for the scenario chosen in Q1.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 3B. Probe fixes (`test/integration/perfComplex.ts`)

- The generated threads are comments-file threads (`test/probe/perfComplexDocument.ts:389-419`
  writes them into `perf-complex.comments.json`), so today the journey's "Reply" measures the move of
  the thread into the document (REVIEW-049), not a reply. In `thread()` (from line 597): send a reply
  twice per round; report the first as "first action (move)" and the second as "Reply". The report
  `context.report.thread` gains one series for the move (for example `firstAction`) beside `reply`,
  `resolve`, `reopen`, `delete`; the log lines say `thread first action (move): <ms>` and
  `thread reply: <ms>`.
- `threadTarget` (lines 588-595) picks `marks[index]` among the unresolved highlights after the list
  changed (a Delete removes one, so later rounds land on another thread than intended): pick the
  thread by its id (`data-okf-comment-thread`) instead. The round chooses an id first, then looks it
  up for each step; when no unresolved highlight exists the current fallback (`commentOnce`) stays.
- The `profiles` entry `thread: async () => { await thread(silent, 1); ... }` keeps working with the
  new report shape.
- Wherever the campaign's report or tables read `report.thread` (`test/integration/perfCampaign.ts`
  and its report writer, if they name the series), the new series is shown and named "first action
  (move)". The KPI thresholds are not changed by this CR.

### 4B (optional). Probe says when "first readable content" is not a paint

- Only if it stays small (02-answers); otherwise it is left to the opening-time CR and the hand-back
  says so.
- `test/integration/perfComplex.ts:248` reports `(state?.fcp ?? seen) - start`: when no paint was
  recorded the figure is the probe's own read time. The open report marks which samples are a paint
  and which are a probe read (a flag or a count per sample set), so a reader of the campaign can tell
  them apart. No change to how the figure itself is computed.

### CHANGELOG

- One line under `## Unreleased` in `CHANGELOG.md` (02-answers): a `fix:` saying that the preview no
  longer jumps after a comment action (reply, resolve, reopen, delete, or the first action on a
  thread of a comments file) when the source editor is beside it and scroll sync is on, with the
  CR reference and PR number as the other lines do.

## Decisions (from `02-answers.md`)

- 4B only if it stays small; otherwise left for the opening-time CR.
- A user scroll of the editor in the 750 ms after a comment action is not followed by the preview
  (same as after a block edit today): accepted.
- CHANGELOG: one `fix:` line (the preview no longer jumps after a comment action).
- Rounds: 4. The campaign runs after CR 1's measure, never at the same time (the Foreman
  serialises); its figures are this CR's own.

## Out of scope

- CR 1 of the split ("Creating a comment on a large document: no reload, cheaper Save and box"):
  the host wait of thread changes, the page plan in `commentPlanMemory.ts`, the compose-box numbering
  in `rawCopyTree.ts`, reloads after Save.
- The opening time (problem 4: 4A, 4C to 4F), the move and Delete times on 2 MB, any KPI threshold.
- Any other change to scroll sync, to `syncEditorToPreview`, or to the block editor's guard.

## Evidence

1. The new session test of 3A passes at the head and fails on the base commit without the fix
   (shown in the round's report).
2. `just check` passes; `just requirements-update` leaves no diff; `okfreq validate --check-links
   --project-root .` and coverage pass for the requirement of Q1 (source and test markers).
3. The `thread` journey on a real VS Code window, one campaign run at a time and nothing else running
   locally (same machine rule), after CR 1's measure and never at the same time:
   - `just perf-campaign --document 500k --journey thread` and
     `just perf-campaign --document 2m --journey thread` (the launch count of the campaign's default,
     or the one the Foreman orders) each complete their 3 rounds with no "outside the viewport"
     failure, and the highlight stays in view after each action.
   - The report shows "first action (move)", "Reply", "Resolve", "Reopen" and "Delete" apart, each
     round on the thread it picked by id (the log shows the same id for the four steps of a round).
   - The figures are reported honestly against the 500 ms limit. The advisor expects the move and
     Delete on 2 MB to stay far over it (one launch with 3A: move 2745 to 5923 ms, Delete 1718 to
     4243 ms); the hand-back does not claim otherwise and does not present the prototype figures of
     `intake/perf-design.md` as this CR's.
4. With 4B done: the open report of one of these runs shows which first-content samples are a paint
   and which a probe read. Without 4B: the hand-back says it was left to the opening-time CR.
5. `just preflight` passes (on Windows, its static and security stages; CI runs the others).

## Questions for the Chief of Staff

- **Q1. Which requirement carries the guard on comment edits?** The request offers two and the
  answers do not choose:
  - (a) widen SwRS-MDOKFSTUDIO-EDIT-132 (today "While a block editor is open and the autosave
    applies an edit...", scope `editing`, derived from StRS-MDOKFSTUDIO-EDIT-012 about the block
    editor) to cover comment actions, with a new scenario; or
  - (b) add a scenario to a REVIEW SwRS, the natural one being SwRS-MDOKFSTUDIO-REVIEW-048 ("A
    comment action edits the open document as one undo step", implemented in `editDocument`), with
    `src/session/features/documentComments.ts` already in its files.
  Both SwRS are `proposed`, so neither needs a re-approval. Recommendation: (b), because the
  behaviour belongs to the comment action and EDIT-132's StRS is about the block editor.
