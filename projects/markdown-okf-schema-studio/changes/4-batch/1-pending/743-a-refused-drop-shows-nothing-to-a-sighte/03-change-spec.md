# Show on screen why a file dropped on the preview is refused

## Goal

A writer drags a file from the VS Code Explorer onto the preview in edit mode. When the drop is refused, nothing is written and nothing shows: the reason goes only to a status element that screen readers read (`.sphinx-preview-selection-status`, clipped to one pixel). A sighted writer cannot tell a refusal from a failure.

After this change, a short notice on screen says that the file is refused and why.

## Decision (owner, 2026-12-29)

- **D1**: show a visible message: a short notice says the file is refused and why.

The answer does not fix where the notice shows, its exact words, or what a partly refused drop does. The parts marked "proposed" below are recommendations; the questions at the end ask for their confirmation.

## What changes

### Behaviour

| Case | Today | After |
| --- | --- | --- |
| The host refuses the whole drop, for any reason it already gives | reason announced to screen readers only | the same announcement, plus a visible notice with the refusal and the reason |
| The drop is accepted | links or images written | unchanged, no notice |
| The page ignores the drag (edit mode off, a block or property editor open, no file in the drag) | nothing happens | unchanged, no notice |

The reasons are those the host already sends; this change adds none and rewords none:

- no file left inside a workspace folder: "Only files inside a workspace folder can be dropped.";
- a document that is not saved: "Save the document before dropping files into it.";
- an open edit or a stale preview, a document changed during the drop, a read-only file;
- a drop next to a block that comes from an included file;
- files that cannot be referenced (another drive, an unusual name), or an edit VS Code could not apply.

A refusal still writes nothing and leaves the document, the selection and the scroll position as they are.

### The notice

- **Place (proposed, Q1)**: inside the preview, next to the insertion bar where the files were dropped, with the look of the reason of a refused block move (`.sphinx-preview-move-status`).
- **Text (proposed, Q2)**: `Drop refused: ` followed by the reason, for example "Drop refused: Only files inside a workspace folder can be dropped."
- **Duration (proposed, Q1)**: it goes away by itself after 6 seconds, like the reason of a refused move. It takes no focus and needs no click.
- **Always in view**: the nearest insertion bar can be outside the window when the files land on a block taller than the window. The notice then shows at the window edge nearest to that bar. The page does not scroll, and the toolbar does not cover the notice.
- **One at a time**: a new refusal replaces the notice shown; an accepted drop removes it.
- **Announced once**: the existing status element stays the only one screen readers read. The visible notice is hidden from them (`aria-hidden="true"`), so the reason is not read twice.
- The reason is written as text, never as markup.

### Code

- `src/core/protocol/hostToPage.ts`: `PreviewBlocksResultMessage.op` gains `"drop"`. Today a drop is answered with `op: "paste"`, so the page cannot tell it from a refused paste.
- `src/session/features/sourceEdits.ts`: `BlocksOp` gains `"drop"`; `handleDropFiles` uses it for every answer, including the refusals of `blocksDocument`.
- `src/session/pageMessages.ts`: `refuseRequest` answers a refused `previewDropFiles` with `op: "drop"`.
- `src/page/features/fileDrop.ts`, and the `FileDrop` interface in `src/page/features/pageRuntimeFeatures.ts`: remember the line of the bar that took the drop, then show, replace and remove the notice. The bar is looked up again by its line when the answer arrives.
- `src/page/features/hostHandlers.ts`: hands a `"drop"` result to the file drop too. `receiveBlocksResult` in `src/page/features/blockSelectionView.ts` keeps its announcement, and an accepted drop still clears the block selection.
- `src/core/preview/styles/editModeStyles.ts`: the style of the notice, from the same theme tokens as `.sphinx-preview-move-status`.

The page is shared by VS Code and the embedded Studio, so the notice is the same in both and depends on no setting: no host or default matrix applies.

### Requirements and changelog

- `requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-075.md`: a scenario for the visible notice (place, text, duration, announced once), and S3 rows that say which refusals show it. `@implements_req` and `@tests_req` markers follow.
- `requirements/tiers/log.md`: a dated entry; then `just requirements-update`.
- `CHANGELOG.md`: one user-facing line under `## Unreleased`.

## Out of scope

- Which files are accepted, and the wording of the host's reasons.
- Drags the page ignores (last row of the behaviour table).
- An answer that arrives after the page took a newer render: the page discards it, as today.
- Refused copy, cut, paste and delete of blocks: their reasons stay for screen readers only.
- A drop where some files are written and others skipped: no notice, as today (proposed, Q3).

## Evidence

- **C1**: a page test in `test/page/runtimeFileDrop.test.ts` drops a file, receives a refused `"drop"` result and finds one visible notice at the bar of the drop, with the refusal and the reason. It fails on the previous code.
- **C2**: page tests show that the notice goes away after 6 seconds, that a second refusal replaces it, and that an accepted drop removes it and shows none.
- **C3**: a page test shows that the status element still holds the reason, and that the visible notice is hidden from screen readers and takes no focus.
- **C4**: a page test shows that a refused `"paste"` result shows no drop notice, and that ignored drags still send no message and show no notice.
- **C5**: tests in `test/session/dropFiles.requirements.test.ts` show that accepted and refused drops are answered with `op: "drop"`, and that the reasons and the unchanged source are as before. The existing assertion that expects `op: "paste"` for a drop changes only for this new name; the pull request says so. The refusal through `refuseRequest` in `src/session/pageMessages.ts` is covered too.
- **C6**: `test/integration/dropFiles.test.ts`, in a real VS Code window, drops the file outside the workspace, then checks that the notice has a visible box inside the window, that its text names the refusal and the reason, and that the source is unchanged. Its existing check of the status element stays.
- **C7**: a check in a real browser or VS Code window drops on a block taller than the window: the notice is inside the window, the toolbar does not cover it, and the page has not scrolled.
- **C8**: before and after screenshots of the refused drop in a light and a dark theme (`STUDIO_DROP_FILES_MODE` set to `cream` and `dark`), in the pull request. No image shows the username or the home folder.
- **C9**: `just check` passes on the rebased head and the pull request CI is green at the same commit. The real-window tests do not run on a pull request, so the integration jobs are also run on the branch with `gh workflow run ci.yml --ref <branch> -f heavy=true`.

## Questions for the Chief of Staff

- **Q1**: where does the notice show? Recommended: in the preview, next to the insertion bar of the drop, for 6 seconds, as a refused block move does. The alternative is a VS Code warning notification, which sits away from the drop and stays until it times out or is closed.
- **Q2**: is "Drop refused: " before the existing reason the right wording? The existing reason alone says why, but not plainly that the file was refused.
- **Q3**: when a drop holds accepted and refused files, the accepted ones are written and the others are skipped without a word. Should the notice cover the skipped files too? Recommended: not in this change, because the request is about a refused drop. Covering them would need a new answer from the host and a new text.
