# CR-778 investigation
Smallest change: in `RenderingController.onReady` (src/session/features/rendering.ts), after the lock branches, render the
current document at once when the ready page has no editor and shows an older revision than the document (guards below).
Open questions for the user: none.
Risk "Patched page": the lock is dropped before `onReady`, so a fix tied to the release misses this path.
Risk "Extra renders": a loose condition re-renders on ordinary ready reports, or loops on a failed render.
Risk "First ready window": an editor opened before the first ready report keeps its lock through a rebuild (existing, narrow).
Risk "CR-777": the base branch does not exist yet; both CRs touch the "preview is stale" area.
Risk "Not run": the cause comes from reading the code; no test or repro was run (worktree has no `node_modules`).

## Cause
1. The autosave (400 ms) posts a non-final `previewEditSave`. The host creates `edits.active` and writes the document.
2. The change event of that write is skipped while `edits.active.applying` (src/session/hostEvents.ts, `refreshPreview`). No
   render is requested and `renderDirty` stays false.
3. The tab switch destroys the webview page (no `retainContextWhenHidden`). On return VS Code rebuilds it from the old
   `panel.webview.html`. `becameVisible` runs `renderIfDirty` (src/session/sessionFactory.ts), which does nothing.
4. The new page reports `previewReady` with `blockEditOpen: false`. `onReady` calls `releaseActiveBlockEdit`; no render is
   queued. The stage stays behind the document, so `currentSourceEdit` (blockEdits.ts) answers "The preview is stale".

## Smallest change
After the `if / else if` on the edit lock in `onReady`, refresh with `{ immediate: true }` when all of these hold:
- `value.blockEditOpen === false`;
- `!preview.edits.lock.shouldDeferReload()` (this keeps a detached or still held edit out);
- `preview.status` is `success` or `recovery` (not `pending`: a render is already coming);
- `preview.stage.activeDocumentRevision !== preview.document.revision`.

`refreshOpenDocument` already exists, but `needsRefresh` alone is also true for `error` and `stale` statuses, so the
explicit revision and status guards are still needed. It takes no `immediate` option; `completeActiveBlockEdit` uses
`refreshPreviewDocument(..., { immediate: true })` for the same reason (the writer waits, no typing pause).

## Files and entry points
- src/session/features/rendering.ts `onReady` (about lines 657-678): the change, with its `@implements_req` marker.
- src/session/pageMessages.ts `handlePageState` (353-393): what runs before `onReady`.
- src/session/features/pageDocument.ts `assignWebviewHtml` (72-79): drops the edit when a new page is assigned; no render.
- src/session/features/blockEdits.ts `releaseActiveBlockEdit` (251-269), `completeActiveBlockEdit` (286-331).
- src/core/state/editLock.ts `onPreviewReady` (131-140), `release` (183-190, clears the page editor too).
- requirements/tiers/swrs/editing/SwRS-MDOKFSTUDIO-EDIT-031.md: add scenario S11 (id free), "a rebuilt page with no editor
  shows the text the lost editor wrote": GIVEN an autosaved block, no final save; WHEN a ready report with no editor ends
  the edit, directly or after the host reloaded an older page; THEN the current document is rendered. Add the files to
  `implemented_in_files` / `tested_in_files`, a verification note, a dated entry in requirements/tiers/log.md, then
  `just requirements-update`. EDIT-032 and EDIT-033 stay as they are; no StRS change is needed.
- CHANGELOG.md `## Unreleased`: one `fix` line.
- The front matter editor takes no edit lock, so its hide flush should already render on show (`deferWhileHidden`). The
  table cell editor uses the same lock path and is covered by the same change (the QA only tried a paragraph).

## Risks
### Patched page
After any earlier in-place patch, `panel.webview.html` is older than the stage. The rebuilt page is caught by
`reportsReloadedDocument` (pageMessages.ts), `assignWebviewHtml` drops `edits.active` and loads the stage record, which
also predates the autosave. The next ready report finds no edit. The condition above does not depend on the release, so it
covers this path; test it. Do not render from inside `assignWebviewHtml`: the new page is still loading there (CR-768).

### Extra renders
A ready report also follows each content patch. Keep all four guards. No size or measured value changes; only the render
count does, so run the whole unit suite and the walks (several count renders).

### First ready window
If the edit opened before the page's first ready report and the tab is left before that report, the rebuilt page's report
is taken as that first one: the lock stays and nothing renders. Pre-existing and very narrow; not part of this CR.
Likewise, a release while an apply is still in flight would drop a queued `pendingText`; it needs a return within ms.

### CR-777
CR-777 (outside change, editor cannot save) is in `hostEvents.refreshPreview` / `trackOutsideChange` and
`blockEdits.handleEditSave` / `currentSourceEdit`; CR-778 is in `rendering.onReady`. Shared: the stale message, the
invariant "the stage lags the document while an edit is held", and probably EDIT-031 or EDIT-135, log.md and CHANGELOG.md.
No code conflict is expected. The worktree is on origin/main 76eab682b: rebase on CR-777 once its branch exists, then check
that 777 did not add a render on release (which would make this one a duplicate) or change the revision check.

### Not run
Confirm the failing test fails before the fix. Run `just dev` first in this worktree.

## Evidence plan
Kind: bug fix with a visible effect.

1. Fast failing test, test/session/editLockReadyRace.test.ts (`loadingPage` already counts renders), tag
   `SwRS-MDOKFSTUDIO-EDIT-031#S11`: `readyRequestId = 1`, `previewEditOpen`, autosave `previewEditSave`,
   `previewReady { blockEditOpen: false }`, expect `renders() === 1` (0 today by reading). Controls: no render while the
   page reports an open editor, and none when the revisions match. A stub of `refreshPreviewDocument` counts the call.
2. Patched-page case in the same style: `assignedRequestId` and the ready report on an older request than the stage, then
   the ready report of the reloaded page; expect one render.
3. User-level failing test, a walk in test/walks/editing.test.ts tagged `StRS-MDOKFSTUDIO-EDIT-004#S2`: open a Studio tab,
   edit mode, click a paragraph, type, wait until the document holds the text, activate another tab, come back; expect the
   typed text on the page, and a click on the block opens it without an error. Run with `npm run test:walks` (Chromium).
4. Screenshots before/after (pull-request guideline, "Screenshots in the PR"): real VS Code, before on a detached worktree
   of the base, after at the pushed head, into `work/verifier/evidence/`. Reuse changes/1-inbox/qa-270102-1037/
   evidence/scripts/repro-stale-tab.mjs (with launch.mjs and lib.mjs): the shot taken after the return. No image may show
   the username or the home folder.

Cannot be shown: the walk's fake window closes the hidden page, so only the real window proves VS Code's own destroy and
rebuild; the two narrow timing windows above are not reproduced.
