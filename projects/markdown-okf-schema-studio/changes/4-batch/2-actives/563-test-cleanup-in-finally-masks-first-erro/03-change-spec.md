# Keep a test's first error when its cleanup in `finally` also fails

Short name: `cleanup-masks-error`. Repository: `gsemet/markdown-okf-schema-studio`, written against
`main` 8d44f0bf ("chore: version 1.15.1"). The project's rules rank above this specification:
`AGENTS.md`, `.agents/constitution.md` (section 3, Tests; section 2, the 1 500-line limit in
`test/`), `.agents/guidelines/ci.guidelines.md` (CI rule 12, a redo only on a proof of
interruption), the commit guidelines. When this text and a rule conflict, the rule wins and the
conflict is reported.

This CR has `01-intent.md` (filed 2026-11-01 from the CR 222 and CR 228 reviews) and no
`02-answers.md`: no grill answer exists. The only decisions here are the words of the intent, cited
as I1 to I3 below. Every choice the intent leaves open is a question of section 8, never a decision;
where sections 4 to 6 need one, they give the recommended answer marked "pending Qn", and they
follow the answer the Chief of Staff brings back.

## 1. Goal

When a real-window test fails, its report must show the failure that happened, not a timeout from
the cleanup that ran after it. Today a `finally` that clicks and waits (put edit mode back, put the
width mode back, unroll the toolbar) can time out on the broken state the failure left, and its
error replaces the assertion in the log: the person reading the CI report chases the wrong cause.

- I1: the known places: `test/integration/radioChoice.test.ts` (the `setEditMode(page, true)` in a
  `finally`, and the `openEditorGuard` `finally` that presses Escape and waits for the editor to
  close), `test/integration/realInput/wideTableTab.ts` (`setWidthMode(page, "margin")`) and the
  c7-1 inner `finally` of `test/integration/realInput/qa210Replays.ts` (`clickToolbarCollapse`);
  other places with the same pattern, to confirm with a grep for `finally` in `test/integration`.
- I2: the fix is either a shared helper that runs the cleanup, logs the cleanup's own error and
  rethrows the first error, or skipping the cleanup when the body already threw.
- I3: proof: a scenario that fails on purpose reports its own assertion, not the cleanup timeout.

## 2. Out of scope

- Any change to `src/`: no product behaviour changes, so no SwRS, no `@implements_req`, no
  `CHANGELOG.md` line, no release note, no feature clip, no writing-skill change. Markers
  (`@tests_req`, `@accepts_req`) that sit on moved test code move with it (requirements guidelines).
- The `finally` blocks of unit, page, site and build tests (`test/core`, `test/page`, `test/site`,
  `test/build`, ...): they clean temporary folders and fakes, with no click or wait.
- `finally` blocks whose only work is synchronous or cannot wait on the page: `dispose()`,
  `browser.close()`, restoring an environment variable, a trace's `dispose()` (for example the
  `undoTrace.dispose()` of `radioChoice.test.ts` line 239).
- The `catch` blocks that enrich an error before rethrowing it (for example `radioChoice.test.ts`
  lines 235-237): they already keep the first error.
- Changing what any scenario checks: no assertion's intent changes (constitution section 3).

## 3. Facts found while writing this specification

### 3.1 The known places at 8d44f0bf (the intent's line numbers have moved)

- `test/integration/radioChoice.test.ts`:
  - lines 196-200, in `run()`: `try { await choices(...) } finally { if (editModeBefore === "on")
    await setEditMode(page, true); }`.
  - lines 322-331, `openEditorGuard()`: `finally` presses Escape, `waitFor("Escape to cancel the
    unchanged editor", ...)`, then `setEditMode(page, false)`.
  - lines 179-184, `withPlan()`: `finally` runs `disposeActivePreviewForTests()`,
    `showTextDocument`, `workbench.action.revertAndCloseActiveEditor`, `fixture.dispose()`.
  - lines 384-386, `readOnlyFile()`: a configuration `update` (no page wait).
- `test/integration/realInput/wideTableTab.ts` lines 203-206: `finally { await setWidthMode(page,
  "margin"); }` (`setWidthMode` is local, line 105).
- `test/integration/realInput/qa210Replays.ts` lines 557-560 (inner, c7-1): `finally` reads
  `toolbarState(page)` and calls `clickToolbarCollapse` (local, line 521); lines 562-564 (outer):
  `setViewport(page, { width: 1400, height: 900 })`.
- `setEditMode` is `test/integration/realInput/harness.ts` line 450; `waitFor` (with a timeout) is
  `harness.ts` line 55 (and a second `waitFor` in `test/integration/previewEditingHelpers.ts`
  line 8); `setViewport` is `test/integration/realWindowViewport.ts` line 54.

### 3.2 The same pattern elsewhere

A grep for `} finally {` in `test/integration` followed within six lines by an `await` of a click,
a key press, `setEditMode`, `setWidthMode`, `setViewport`, `waitFor`/`waitForRender` or a toolbar
click finds these files (line of the awaited call; a few hits are after the `finally` ends and are
false positives to drop at triage):

`acceptance/trust-security.restricted.acceptance.ts` 67, `checkboxToggle.test.ts` 154,
`detachedSaveWindow.ts` 34-35, `dropFiles.test.ts` 160, `editKeys.test.ts` 109,
`findInPreview.test.ts` 377, `gridCardEditorBlur.test.ts` 159, `listItemMoves.ts` 50, 64,
`mystBlocksWindow.ts` 233, `pasteUrl.test.ts` 164, `performanceProbe.ts` 253,
`previewEditing.test.ts` 430, `previewEditingSchemaSteps.ts` 114, 116, 173, `radioChoice.test.ts`
199, 327-330, `realInput/blockKeys.ts` 211-212, 382-383, 480, 501, `realInput/findAfterClick.ts` 65,
`realInput/flushBeforeNavigate.ts` 77, `realInput/frontmatterFields.ts` 350,
`realInput/previewWindow.ts` 364, 428, 650, `realInput/qa210Replays.ts` 559, 563,
`realInput/renderPatching.ts` 144-146, 382-384, 411, 515, `realInput/wideTableTab.ts` 205,
`realWindowGaps.ts` 225, `reviewComments.test.ts` 200, `saveKey.test.ts` 133, `tableMoves.ts` 80,
`tableStructureReal.ts` 146, `windowSwitchKeys.test.ts` 140.

About 40 more `finally` blocks in `test/integration` only run VS Code commands
(`workbench.action.closeAllEditors`, `revertAndCloseActiveEditor`) or configuration `update`s; they
can also reject, but do not wait on the page.

### 3.3 Precedents in the tree

- `acceptance/trust-security.restricted.acceptance.ts` line 67:
  `await setEditMode(page, false).catch((error: unknown) => console.log(...))` logs and swallows the
  cleanup error ("leaving edit mode failed: ..."), whether the body passed or not.
- `performanceProbe.ts` lines 253-254: `.then(undefined, () => undefined)` swallows silently.
- No helper for this exists: no `AggregateError`, `SuppressedError`, `withCleanup` or similar in
  `test/`. `tsconfig.json` targets `ES2022` with lib `ES2022`, so `SuppressedError` and `await using`
  are not available without a lib change.

### 3.4 What a failure does to the run

- `test/integration/trusted-suite.ts` `runNamedStep()` logs the step's failure line and rethrows:
  the first failed step ends the launch, so after a failure the later steps of the same window do
  not run. The cleanup's job after a failure is therefore mainly to leave nothing that changes the
  error; after a pass, it puts the saved preferences back for the next scenarios (edit mode, width
  mode, toolbar state, settings, viewport).
- These files run only in the real VS Code jobs (`integration`, `acceptance`, `stress`), on a push
  to `main` or `gh workflow run ci.yml --ref <branch> -f heavy=true`, not on a pull request.
- Unit tests under `test/build/**/*.test.ts` run in `just check` (`npm run test:unit`, glob
  `out/test/{build,...}/**/*.test.js`); `test/build/hangWatchdog.test.ts` already tests a helper of
  `test/shared/` this way. `test/build/cleanup.test.ts` already exists and tests something else, so
  the new files need another name.

## 4. Areas the change touches

- A new shared helper module, recommended `test/shared/finallyCleanup.ts` (pending Q1, Q3), and its
  unit test `test/build/finallyCleanup.test.ts`.
- The `finally` blocks of section 3.1, and of section 3.2 per Q2.
- `.agents/glossary/common.md` if the helper's name becomes a shared term.
- `CONTRIBUTING.md`, the integration-test section, one paragraph: a cleanup that waits on the page
  goes through the helper.

## 5. What changes (recommended answers, pending section 8)

### 5.1 The helper (pending Q1)

Recommended form (I2, first option): one exported async function, for example
`withCleanup<T>(body: () => Promise<T>, cleanup: () => Promise<void>, label: string): Promise<T>`.

- The body passes, the cleanup passes: returns the body's value.
- The body passes, the cleanup throws: the cleanup's error is thrown (a failed cleanup after a pass
  would leave the next scenarios in the wrong state, and must not be hidden; pending Q1).
- The body throws, the cleanup passes: the body's error is thrown, unchanged (same object, so stack
  and message stay).
- The body throws, the cleanup throws: the body's error is thrown, unchanged; the cleanup's error is
  written to the log on one line naming the label, for example
  `cleanup "<label>" failed after an earlier error: <cleanup error>` (`console.error`, so it lands
  in the step's log next to the failure line of `trusted-suite.ts`).
- The cleanup runs exactly once in every case and is awaited; a synchronous throw from the body or
  the cleanup is treated like a rejection.

The alternative of I2 (skip the cleanup when the body threw) is Q1(b).

### 5.2 The call sites (pending Q2)

Each `finally` of section 3.1 that awaits a page action is rewritten through the helper, keeping
its steps and its order:

- `radioChoice.test.ts`: the `setEditMode(page, true)` of `run()` and the Escape / `waitFor` /
  `setEditMode(page, false)` cleanup of `openEditorGuard()`; `withPlan()` per Q2.
- `wideTableTab.ts`: `setWidthMode(page, "margin")`; the `assert.equal(bufferText(document), ...)`
  after it stays after it.
- `qa210Replays.ts`: the inner `clickToolbarCollapse` cleanup and the outer `setViewport`.
- The places of section 3.2 per Q2. The two precedents of section 3.3 move to the helper only if
  Q2 includes them (they already keep the first error, but `trust-security.restricted` also hides a
  failed cleanup after a pass, and `performanceProbe` hides it always).

No other line of these scenarios changes. A file that would pass 1 500 lines is split (none is close
today, and the helper shortens each site).

## 6. Evidence

Each check reads the files at the head under test, never a copy.

1. `test/build/finallyCleanup.test.ts`, in `just check`, imports the shipped helper and checks the
   four cases of section 5.1 with a body and a cleanup built in the test: the first error is the same
   object as the body's rejection; the cleanup ran once; the log line names the label and the
   cleanup's error; after a passing body, a failing cleanup's error is thrown. A cleanup that rejects
   after a short timeout stands for the real `waitFor` timeout. This is the "scenario that fails on
   purpose" of I3 at unit level (pending Q4). It fails on the previous code because the helper does
   not exist; a plain `try/finally` written in the same test shows the masking it replaces.
2. A grep at the head under test: no `finally` of the sites chosen by Q2 still awaits a page action
   directly (the PR lists the sites changed and the ones left, with why).
3. A real-window check (pending Q4): one run of a changed scenario with an assertion made to fail on
   purpose (a local edit, not committed), whose log shows that assertion's message as the failure and
   the cleanup line after it; the log excerpt is pasted in the PR (no username or home folder in it).
4. The real VS Code jobs pass on the branch: `gh workflow run ci.yml --ref <branch> -f heavy=true`
   (`integration (1)`, `integration (2)`, the acceptance shards), since only they run these files.
5. `just preflight` passes (static and security stages on Windows; CI runs the others).

## 7. Delivery

One pull request, `test:` commits (no scope: scopes are for `feat` and `fix` only), no
`CHANGELOG.md` line ("No user-facing change").

## 8. Questions for the Chief of Staff

- Q1 (I2, the form): (a) a shared helper that always runs the cleanup, logs its error and rethrows
  the body's first error (section 5.1, recommended: after a failure the cleanup still tries to put
  preferences back, which matters when a scenario redoes a step on a proof of interruption, CI
  rule 12); or (b) skip the cleanup when the body threw (simpler, no masking possible, but leaves
  edit mode, width mode, toolbar state or settings changed after any failure). And with (a): after a
  passing body, does a failing cleanup fail the test (recommended) or only log?
- Q2 (I1, the reach): only the places the intent names (section 3.1: `radioChoice.test.ts`,
  `wideTableTab.ts`, `qa210Replays.ts`); or also every `finally` of section 3.2 that awaits a page
  action (about 30 files, recommended so the pattern has one form); or also the `finally` blocks that
  only run VS Code commands or configuration updates (about 40 more)? And do the two precedents of
  section 3.3 move to the helper?
- Q3: where the helper lives: `test/shared/finallyCleanup.ts` (recommended: pure, no Playwright or
  `vscode` import, testable in `just check`) or `test/integration/realInput/harness.ts` next to
  `setEditMode` (not reachable by the unit tests without loading the harness)?
- Q4 (I3, the proof): is the unit test of evidence item 1 enough as the "scenario that fails on
  purpose", or is the real-window run with a deliberately failing assertion (evidence item 3) also
  required? A committed real-window scenario that fails on purpose cannot stay in the suite.
