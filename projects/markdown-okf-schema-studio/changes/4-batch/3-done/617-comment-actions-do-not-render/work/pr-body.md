## Summary

Saving, replying to, resolving, reopening or deleting a review comment on a large document should show its result at once. Two cases still forced a render of the whole document: a creation under a `conf.py` that enables MyST extensions, and a diagnostic on or below the changed line. This pull request removes both.

## Deliverables

- The placement check of a new comment, of a move into the document and of an image or code target now renders with what the shown page was rendered with (extensions of the `conf.py`, included files, source path), so it applies in place under such a `conf.py`.
- A diagnostic on or below the changed line is shifted with the text (status region of the page and Problems panel) instead of forcing a render; a diagnostic inside the lines the action writes still renders.

## Changes

- `src/core/render/mystRenderContext.ts` builds the render context once; `renderPreviewSource` and the placement check share it.
- `planNewThread` takes that context; the held pages are keyed by text, source path and extensions.
- `src/session/features/placementContext.ts` builds the context from the shown stage; the extension check in `send()` of `threadChanges.ts` is removed.
- `src/core/comments/threadChangeDiagnostics.ts` shifts the diagnostics with the line map; `previewThreadChange` gains an optional `movedDiagnostics` field applied to the status region of the page; `DiagnosticsController.republish` updates the Problems panel.

## Impacts

No visual change. The status region and the Problems panel are updated in place, and the message from the host to the page gains an optional field. Creating a comment under a `conf.py` with MyST extensions no longer renders the whole document.

## Blast radius

Grade: 2. The placement check is shared by every comment creation; the equality tests compare the in-place page with a full render. Revert is a plain `git revert`.

## Known gaps

- **UNVERIFIED:** no speed or memory figure is claimed. The before and after figures are unmeasured: they need a real VS Code window on the owner's machine. To measure them later, run `just perf-campaign --document 500k,2m,comments` on the base commit and on this head, and compare the two reports.
- The cost test of the placement check at 250 and 1,000 blocks is a `todo` test: the chunk cuts shift when a comment adds lines, and the chunk-stability work is not on `main`.
- **UNVERIFIED:** the web host has no equality test for these actions, and its host reads no `conf.py`; the web host cells of the hosts table are not proven.
- The five actions are covered by Chromium equality tests, not by `test/page/editEqualityCorpus.ts`, whose edits are text transformations.

## Test plan

- [x] New or changed tests (they fail on the previous code): counter cases for create and move with extensions, and 12 session cases with a diagnostic below, fail before and pass after; Problems panel test; Chromium status-region equality tests; a diagnostic inside the written lines still renders
- [x] Requirements: SwRS-MDOKFSTUDIO-REVIEW-076, REVIEW-046, MYST-018, MYST-019 updated, `just requirements-update` run
- [x] Changelog: one `perf:` line under Unreleased naming both cases, with no figure
- [x] Local gates: unit, session and Chromium comment tests pass, at 53283d7
- [x] Review: approved at 53283d7 (carried from 6d8f512)
- [x] CI green at 53283d7 (pull request run and heavy run)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
