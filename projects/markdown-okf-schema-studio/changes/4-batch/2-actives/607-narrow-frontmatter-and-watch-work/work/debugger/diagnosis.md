# Diagnosis: CR-607, heavy CI run 49013357363, job `integration (2)` red

Head tested: 37d203fb22707775b66155b93656e76393e38f82 (PR 699). Base: main a143d07 (the CR is one commit on top of it).

## Verdict

- Attempt 1 of `integration (2)`: infrastructure (the VS Code 1.150.0 download aborted). Not this change.
- Attempt 2: a real failure of one step, `preview-editing`, in `stepBodyEdits`.
  Assertion `previewEditing.test.ts:729`: `Expected values to be strictly equal: 22 !== 21`.
- The failure is an EXTRA render (the preview shows revision 22 while the open autosave edit started at
  revision 21). It is NOT a lost refresh and NOT a stale table (those would time out in a `waitFor`, not
  fail an equality).
- Cause: NOT PROVEN to be this change, NOT PROVEN to be a pre-existing flake. One data point only, and no
  repetition has been run (CI guideline rule 12: a flake is proved by repetition). Rule 9 forbids hiding it by a retry, and the
  CR's one re-run is already spent.
- What is established: the change adds no new render-request path, but it changes WHEN host file events
  arrive (watchers are now created and disposed dynamically per folder after each render, instead of
  one always-armed recursive `**/*` watch). A late or early file event around the step boundary is the
  most plausible trigger of the stray render. This is a hypothesis, not a finding.

## Evidence

1. Log `work/ci-49013357363-b.log` (attempt 2):
   - `STEP start: preview-editing` at 19:21:46.
   - `STEP failed: preview-editing (28163 ms): Expected values to be strictly equal: 22 !== 21`.
   - Stack: `stepBodyEdits (out/test/integration/previewEditing.test.js:645:12)` called from `run (previewEditing.test.js:1191:9)`.
     The compiled line 645 maps to `test/integration/previewEditing.test.ts:729`.
   - Then `Exit code: 1`; the `report` and `checks` jobs fail only as a consequence.
2. The assertion (`test/integration/previewEditing.test.ts`, `stepBodyEdits`, lines 677-757):
   `previewEditOpen` and `previewEditSave` (`final: false`, an autosave) are sent without awaiting, then the
   test waits for the document text, then asserts
   `getActivePreviewForTests()?.documentVersion === autosaveContext.revision` (21), and
   `document.version !== autosaveContext.revision`. The hook (`src/host-vscode/testHooks.ts`, `shownVersionAfter`)
   returns the max of the requested version and the stage revision, so a 22 means a render request or a
   stage for revision 22 existed while the edit should have held the preview at 21.
3. Step order (`previewEditing.test.ts` ~1312-1322): `stepSchemaOrderAndBadge`, then `stepBodyEdits` (failed),
   then `stepTableAndInsert`, `stepEditLock`. The step before (`previewEditingSchemaSteps.ts`, 69-118) replaces
   the whole document with `applyEdit` several times and restores the original text in a `finally`: the
   renders and file events of that step are still settling when `stepBodyEdits` starts.
4. Main and history:
   - main a143d07 ran green in its heavy CI; the HEAD under test is a143d07 plus only the CR commit.
   - The main run 48945690896 `integration (2)` failure was a VS Code download error (ETIMEDOUT / ENETUNREACH),
     not this test.
   - The other recent heavy runs of `integration (2)` that I fetched (`scratch/int2-49011795253.log`,
     `int2-49003770071.log`, `int2-48994634291.log`, `int2-48952827953.log`) show no failure of this step.
   - So: no earlier occurrence of this assertion, and no occurrence on main. That is a weak signal (few samples).
5. Code reading of commit 37d203fb (`git show`):
   - New: `src/session/dependencyWatch.ts` (per-folder non-recursive `*` watch through `sharedWatchers.acquire`,
     `sync()`), `FrontmatterController.analysisOf / invalidateLinks / invalidateAllLinks`, link reuse in
     `src/core/frontmatter/okfFrontmatter.ts`.
   - `rendering.ts` calls `dependencyWatch.sync()` after `preview.stage = result.stage`, before `updatePreview`.
   - `sessionFactory.ts` replaces the recursive `**/*` watch with `new DependencyWatch(...).sync()`.
   - File events still go through `hostEvents.refreshReferencedPath` / `deferWhileEditing` and the edit lock;
     a document change is gated by `edits.active?.applying`. I found no new path that requests a render.
   - Remaining unknown: a file event (or the 150 ms link enrichment timer, `LINK_ENRICHMENT_DEBOUNCE_MS`)
     reaching the session between the end of `stepSchemaOrderAndBadge` and the moment `edits.lock` is
     taken by the unawaited `previewEditOpen`. In that window nothing defers the event, and the render for
     revision 22 can be queued.
6. Fast checks I ran in the worktree (no file changed): `node scripts/node-test.mjs unit
   "out/test/session/{dependencyWatch,frontmatterOnce,eventFanOut,linkEnrichment,links,previewManager}.test.js"`
   gives 50 tests, 50 pass. These use fake watchers and a render queue that is not run: they cannot reproduce the
   CI timing, so they neither prove nor disprove the hypothesis.
   Running `node --test out/test/session/*.js` directly fails on a markdown-it / markdown-it-dollarmath import
   (`Cannot find module ... markdown-it/lib/common/utils.js`): that is the plain runner, not the project script.

## Reproduction

- Real window, Linux xvfb as in CI: `just ci-integration 2`, that is
  `node out/test/integration/run-tests.js --part 2` (trusted steps: setup, preview-smoke, real-input, preview-editing).
- On the branch: `gh workflow run ci.yml --ref chantier/batch-14/cr-607-analyse-the-frontmatter-once-per-edit-an -f heavy=true`.
- I did not reproduce it locally: the local real window takes over the desktop and its timing is not the CI Linux one.
  The failure has been seen once.

## Where to look and what to do (no fix proposed here)

1. Prove or clear the change by repetition: run `integration (2)` N times (N >= 10) on 37d203fb and on a143d07
   (`just ci-stress` style repetition, or dispatches). A rate difference attributes it to the CR; equal rates make it
   a pre-existing flake of `stepBodyEdits`, to be fixed at its cause (rule 12), not retried.
2. Name the stray render: add a temporary log or probe (in a Coder branch, not here) on every call that queues a render
   (`refreshReferencedPath`, `refreshPreviewDocument`, link enrichment `refresh`) with the `edits.lock` state and the
   revision, and print it in the `stepBodyEdits` failure message. This tells whether the revision-22 render comes from a
   file event (dependency watch), from the enrichment timer, or from the previous step's tail.
3. If it is the previous step's tail: the test should wait for the preview to be idle at the current revision
   (`waitForCurrentPreview`, and no pending render) before `currentContext(document)` and before the unawaited
   `previewEditOpen` / `previewEditSave` sends. If it is a file event arriving before the lock: the lock should be
   taken (or events deferred) before the first await of the edit open, in `src/session/hostEvents.ts` /
   `src/session/features/blockEdits.ts`.
4. Until one of these is done, the honest status is "red once, cause unproven", not "flake" and not "regression".

## Files

- Logs: `.../607-narrow-frontmatter-and-watch-work/work/ci-49013357363.log`, `ci-49013357363-b.log`.
- Scratch (not published): `.../work/scratch/artifacts-49013357363/`, `main-48945690896-int2.log`, `int2-*.log`.
- Code: `test/integration/previewEditing.test.ts` (729), `test/integration/previewEditingSchemaSteps.ts`,
  `src/host-vscode/testHooks.ts`, `src/session/dependencyWatch.ts`, `src/session/hostEvents.ts`,
  `src/session/features/frontmatter.ts`, `src/session/rendering.ts`.
