# CR-768 diagnosis: a second full page while the first loads leaves render 2 hidden

Cause: during the first render of a fresh window, an event that does not change the document queues a
second render of the same revision; it is assigned as a second full page, and VS Code's webview swap
can then keep it hidden for good. Product defect, unrelated to reduced motion or themes.
Not proved:
- which event queued render 2 in CI (file watcher or colour theme): "2. Why two full pages"
- the late-load order inside CI (read in VS Code's code and replayed, not traced): "1. CI takes that path"
- the proposed fix in a real VS Code (tried in memory on host and session tests only): "3. Smallest change"

## CI facts
- Main run 53200751152, attempt 1, job 164747207276 `acceptance (theme-zoom)`: failed at
  `preview-007-s2-reduced-motion`. Attempt 2 (job 164778208069) passed, so the run list shows success.
- PR 938 run 53169563544, job 164648376450: same step, same frames (page of requestId 1 visible, page
  of requestId 2 "hidden", expected requestId 2).
- Frequency: theme-zoom ran in 56 of the last 150 non-pull_request ci.yml runs, 2 red, both this one.
- The same frame signature is in 7 failed jobs of 6 groups (theme-zoom twice, palette-slash,
  table-editing, layout-width, gfm, trust-security), each at the FIRST step of its window, all on VS
  Code 1.151.1: `evidence/debugger-ci-frames.txt`. The other failed jobs have no hidden frame.

## 1. CI takes that path
- Two full documents, requestIds 1 and 2, both version 1, are in the webview (5 logs give the ids; the
  2 older ones show the same frame list). A content patch makes no frame; only a second assignment does.
- VS Code 1.151.1 `pre/index.html` (identical to 1.151.0) has one `loadTimeout` for all frames. Page 1
  is promoted by the 200 ms fallback before its `load`; page 2 is written as pending; page 1's late
  `load` clears page 2's timer and swaps nothing. Page 2 stays hidden, yet its script runs and reports
  ready, so the host holds render 2 and the visible page is render 1.
  Found by reading: had page 1 still been pending, page 2 would have removed it.
- Replay of that file in headless Chromium: `evidence/debugger-swap-sweep.txt` (hidden when page 1's
  load fires after its fallback while page 2 is still waiting; shown otherwise).
- This replaces CR-767's open point "1.151.1 not read".

## 2. Why two full pages
- `session.dependencyWatch` watches the document's folder from session creation, before the first
  render. A create or change event of the document itself reaches
  `HostEvents.refreshReferencedPath`. Its "unchanged save" skip needs a shown status and a stage, so
  during the first render it queues request 2 for the same revision.
- `ViewStateController.notifyTheme` does the same for a colour-theme event, stage or not.
- Render 2 is then shown while page 1 has not reported ready: `pageHasStage` is false, so no patch,
  a second full page.
- Reproduced on the host harness: `evidence/debugger-second-render.txt`. create, change and theme
  during the first build each assign pages 1 and 2; no event assigns page 1 only.
- CI logs carry no counter, so the trigger is not known. Most likely (inference): the late watcher
  event of the fixture file written just before the preview opens. A theme event at window start is
  the other candidate. Settings change re-shows the same requestId, so it is not this one.

Reproduce (cwd = worktree, after `npm run compile`; `P` = `<CR>/work/debugger/probes`):

    node --import ./scripts/register-myst-patches.mjs P/second-render.js <worktree> <none|create|change|theme> [after-first-page]
    node P/swap-sweep.js <worktree> <CR>/work/scratch/vscode-1.151.1-pre/index.html

## 3. Smallest change at the cause
Do not queue a render that only repeats the first one. One predicate, for example in
`src/session/features/rendering.ts`:

```ts
/** Before the first page, while a render of the shown revision is already queued or building. */
public firstRenderQueued(session: PreviewSession): boolean {
  const { phase, request } = session.queue.getState();
  return !session.stage && (phase === "debouncing" || phase === "building")
    && request?.document.id === session.documentUri
    && request.documentVersion === session.document?.revision;
}
```

Use it in two places only:
- `src/session/hostEvents.ts`, `refreshReferencedPath`, active-document branch: inside
  `if (sourceAvailable && session.document)`, skip `deferWhileEditing(... refreshOpenDocument)` when
  true. Keep the `setMissingSource` path, the dependency branch and `sharedRenders.invalidate()`.
- `src/session/features/viewState.ts`, `notifyTheme`: skip the `theme-render` refresh when true. The
  theme is not a build input, and the page reads `host.theme.kind` after the last wait of `showPreview`.

Safe because the render reads the buffer: a real disk change moves the revision, which queues its own
render. Do not put the guard in `refreshOpenDocument`/`refreshPreviewDocument` (settings and
dependency refreshes must still run).

Trial without touching the worktree (`P/guard.cjs` wraps the compiled methods):
- probe: create, change and theme during the first build now assign one page;
- `test/{host,session,host-memory,host-vscode}` with it injected: 1339 of 1339 pass
  (`evidence/debugger-tests-with-guard.txt`). So no existing test needs adapting.

Not covered by this change (same VS Code race, no known CI occurrence):
- a theme event after page 1 is assigned and before it is ready (probe: still two pages);
- an event after the build ended and before the page is assigned (`phase` is no longer building; not
  probed);
- a real edit or a dependency change while the first page loads.
Closing those means never assigning a full page over an unready one, which is CR-767's wait patch
(13 of 80 host tests broke). Not needed for the triggers above.

Test to add (`test/host/firstRender.test.ts`): give `openPreview` in `hostHarness.ts` an optional
callback run once the panel exists and before the first tick; from it fire `created`/`changed` of the
live watchers for the document, then `changeColorTheme`; assert one full rendered document in
`session.assignments`. The fake watcher ignores its glob: fire only on `*` and `**/*.md` watchers
(see `P/second-render.js`). It fails today and passes with the guard (probe). Requirements: a scenario
under SwRS-MDOKFSTUDIO-WORK-011 (and PREVIEW-027 if the theme guard is kept), markers, log entry,
`just requirements-update`.

## Trace, to settle the trigger in CI
Add it with the fix; it also prints on green runs, so one heavy run shows how often each event lands.
- `src/session/previewSession.ts` probe: new `themeChanges`, incremented in `notifyTheme`; expose it in
  `src/host-vscode/testHooks.ts` next to `activePathChanges`.
- `test/integration/acceptance/support.ts`: `previewState()` also returns `activePathChanges` and
  `themeChanges`; `waitForShownPreview` logs `SHOWN <basename>` with `requestId`, `htmlAssignments`,
  `contentPatches`, `activePathChanges`, `themeChanges`.
- `test/integration/acceptance/previewWalk.ts`, `runPaths` catch: log the same fields.

Read it at a window's first `SHOWN` line or failure, without the fix: requestId 2 with
`activePathChanges` 1 or more = watcher; with `themeChanges` 1 or more = theme; both 0 = another
source, then log in `PageDocumentController.assignWebviewHtml` (the only full assignment).

## Proof wanted by the CR
Several green heavy runs alone prove little: the signature reds roughly one heavy run in eight across
all groups (7 jobs for about 56 heavy runs, an estimate), so five green runs happen by luck about half
the time. Take the new host test as the proof, plus the CI counters, plus the heavy runs.
No retry, skip or longer timeout.
