# Make QA replay c6-2 pass when the stem watcher event lags

Short name: `link-hint-test-watcher-lag`. Repository: `gsemet/markdown-okf-schema-studio`, written
against `main` 8d44f0bf ("chore: version 1.15.1"). The project's rules rank above this
specification: `AGENTS.md`, `.agents/constitution.md`, the requirements guidelines
(`requirements/guidelines/requirements.guidelines.md`, `requirements/guidelines/project.guidelines.md`,
"During a change"), `.agents/guidelines/git-commit-message.guidelines.md`. When this text and a rule
conflict, the rule wins and the conflict is reported.

This CR has no `intake/request.md` and no `02-answers.md`: no grill answer exists. The only input is
[01-intent.md](01-intent.md) (filed 2026-11-01 from CR 228, round 2 Inspector review), cited as I1
to I3 below. Every choice the intent leaves open is a question of section 8, never a decision;
where section 5 needs one, it gives the recommended answer marked "pending Qn", and the section
follows the answer the Chief of Staff brings back.

A first attempt ran in the Chantier eval (CR-103, batch `p3-chantier-test`, stopped 2026-11-04,
blocked on the preflight, never committed, no PR; see [work/02-chantier-eval.md](work/02-chantier-eval.md)).
Its clone `markdown-okf-schema-studio-chantier-test` no longer exists on this machine: nothing of it
is reused.

## 1. Goal

The real-input replay c6-2 ("link hint ignores the document folder") writes its link target file
right before it opens the preview. If the extension's cached filename-stem index has not been
invalidated by then, the first render shows the `related` link unresolved and the test times out on
"the table to resolve the related target". No failure has been seen yet; the owner wants the risk
closed before it shows up as a CI flake.

- I1: the precondition itself is deterministic (unique stem, repository only) and stays as it is.
- I2: the fix is one of: wait for the workspace file-watcher create event on the target before
  opening the preview, or force a re-render inside the `waitFor`.
- I3: proof: the replay passes with an artificial delay on the watcher event.

## 2. Out of scope

- Any change to `src/`. In particular, the product behaviour found in section 3.3 (a new target file
  does not update an open preview's link until its next render) is not changed here; whether it
  becomes a CR of its own is Q3.
- The other QA 210 replays of `test/integration/realInput/qa210Replays.ts`, and the scenario's
  steps after the table resolves (list editor, warning on `X`, no warning after Backspace, Escape,
  unchanged buffer): they stay as they are.
- The precondition `assertTargetBeyondDropdownCap` and the `LINK_HINT_TARGET` naming (I1).
- SwRS text, release notes, `CHANGELOG.md`, the writing skill `skills/writing-for-markdown-okf-schema-studio/`
  and a feature clip: no behaviour and no rendered syntax change.
- CI workflows and `ci-*` targets: the replay already runs in the real VS Code jobs.

## 3. Facts found while writing this specification

### 3.1 The scenario

`scenarioLinkHintMatchesTable` in `test/integration/realInput/qa210Replays.ts` (the intent's path
`test/integration/qa210Replays.ts` has moved under `realInput/`), lines 296 to 323:

1. `withDocument("realinput-qa210-c6-2", LINK_HINT_DOCUMENT, ..., LINK_HINT_SCHEMA)` creates a
   fixture folder `test/integration/fixtures/realinput-qa210-c6-2-XXXXXX/` (`createFixture` in
   `test/integration/realInput/harness.ts`, `fixturesRoot` under the repository root) holding
   `smoke.md` and its `_schema`.
2. Line 298: `fs.writeFileSync(<fixture>/<LINK_HINT_TARGET>.md)`.
3. Line 299: `assertTargetBeyondDropdownCap` builds the test's own `MarkdownStemIndex` (the test
   imports `src/` directly; the extension runs from `out/bundle/extension.js`, so it is another
   module instance and another cache: this precondition says nothing about the extension's index).
4. Lines 300 to 307: `openSidePreview`, `waitForRender`, `setEditMode(page, true)`, then
   `waitFor("the table to resolve the related target", ...)` on
   `tr[data-okf-field="related"] a[data-sphinx-preview-navigation^="okf-link:"]`, with the default
   10 s timeout of `waitFor` (`harness.ts`, polls every 25 ms).

It runs in the full real-input sequence (`test/integration/realInput/run.ts`, line 346, after many
other scenarios) and alone with `STUDIO_REAL_INPUT_SCENARIO=qa210-replays`.

### 3.2 Why a lagging watcher can fail it

- The extension's index cache is `getCachedMarkdownStemIndex` in `src/core/frontmatter/stemIndex.ts`
  (lines 188 to 214). An entry is rebuilt only when `invalidateStemIndex` drops it or when
  `rootRevision` changes; `rootRevision` reads the `stat` of each root folder only. The roots are the
  workspace folders (the repository root among them, which the precondition checks); creating a
  file in `test/integration/fixtures/<fixture>/` does not change the repository root's `mtime`, so
  the revision stays the same.
- `invalidateStemIndex(canonicalRoot)` is called by the watcher of `HostEvents.watchStemRoot`
  (`src/session/hostEvents.ts`, lines 221 to 232; `**/*.md`, `onDidCreate` and `onDidDelete`),
  armed for every workspace folder at activation (`src/host-vscode/activation.ts`, line 215).
- The fallback in `src/core/frontmatter/fileLinks.ts` (lines 285 to 290) rebuilds the index only
  when an indexed file has disappeared (`lookup.unavailable`), never for a file the index lacks.

So when an earlier scenario of the run has cached the repository root's index, and the create event
of the target reaches `watchStemRoot` after the first render's link inspection, that render marks the
link unresolved.

### 3.3 Why the wait never recovers

The watcher only invalidates: nothing renders the preview again when the event lands. The document
does not change, so no edit triggers a render either. The `waitFor` therefore times out even if the
event arrives one millisecond after the render. This is also the behaviour a user sees when the
target file of an open preview's stem link is created outside the editor (Q3).

### 3.4 What the two options of I2 can prove

- A test-side `vscode.workspace.createFileSystemWatcher` on the target sees the same VS Code event
  as the extension's watcher, but its firing does not prove the extension's listener has run. The
  artificial delay of I3 can only be injected in the extension's code (section 6), and there it
  delays the extension's listener and not the test's: the "wait for the event" option alone fails
  the proof of I3.
- `markdown-okf-schema-studio.refreshPreview` (`REFRESH_COMMAND_ID`, `src/host-vscode/activation.ts`,
  line 143) calls `PreviewManager.refreshActive` (`src/session/previewManager.ts`, line 696):
  `prepareRefresh` drops the shared render cache, then the document is rendered again, which inspects
  the links through `getCachedMarkdownStemIndex` and so sees an index the late event invalidated. It
  falls back to the session's document when no text editor is active (the webview holds the focus).
  Re-running it inside the `waitFor` passes whatever the delay, up to the timeout.

## 4. Decisions

None: there is no `02-answers.md`. The intent's two candidate fixes (I2) and the shape of the proof
(I3) are questions Q1 and Q2. Section 5 follows the recommended answers, pending them.

## 5. What changes

### 5.1 `test/integration/realInput/qa210Replays.ts` (pending Q1)

Recommended: force a re-render inside the `waitFor` of `scenarioLinkHintMatchesTable`.

- The predicate of `waitFor("the table to resolve the related target", ...)` keeps its check (one
  `okf-link:` anchor in the `related` row). When it is not yet true, the scenario runs
  `vscode.commands.executeCommand("markdown-okf-schema-studio.refreshPreview")` (import
  `REFRESH_COMMAND_ID` the way `COMMAND_ID` is reached in `harness.ts`, or a small helper
  `refreshPreview()` in `harness.ts` if none exists), at most once a second (not on every 25 ms
  poll), so a render can finish between two refreshes.
- The `waitFor` description says why it refreshes, for example "the table to resolve the related
  target (refreshing until the stem watcher's event has landed)".
- A comment above the write of line 298 states the race of sections 3.2 and 3.3 in two or three
  lines: the extension's stem index learns of the new file only through its watcher, and nothing
  renders again when that event lands.
- The refresh runs before the click on the link, with no editor open, so it replaces nothing the
  scenario has typed. `waitFor` already tolerates a detached frame (`detachedFrameError`), which a
  refresh may cause.
- Nothing else of the scenario changes (section 2). The `@tests_req SwRS-MDOKFSTUDIO-FMEDIT-010#S7`
  and `#S9` markers stay on the function.

If Q1 is answered "both", the scenario also arms a test-side watcher on the target's folder before
the write and awaits its create event (bounded by the same 10 s) before `openSidePreview`, then
keeps the refreshing `waitFor` above. If Q1 is answered "wait for the event only", Q2's proof cannot
be met as written (section 3.4) and the Chief of Staff restates the proof.

### 5.2 Requirements

No behaviour changes and no requirement is touched: no SwRS edit, no `requirements/tiers/log.md`
entry. `just requirements-update` is run and shows no change (the markers do not move).

### 5.3 Commit

One commit, type `test`, no scope (the allowed scopes are for `fix` and `feat` only), for example
`test: refresh the preview until replay c6-2 resolves its new link target`.

## 6. Evidence

1. The proof of I3 (pending Q2), recorded in the PR body, never committed. A temporary patch on the
   branch's working tree:
   - in `HostEvents.watchStemRoot` (`src/session/hostEvents.ts`), the `invalidate` listener runs
     after `setTimeout(..., 3000)`;
   - in `scenarioLinkHintMatchesTable`, before the write of the target, the side preview of the
     fixture document is opened, rendered and closed once, so the extension's index of the
     repository root is cached without the target whatever ran before.

   With the patch, `STUDIO_REAL_INPUT_SCENARIO=qa210-replays npm run test:integration -- --trusted-only`
   (after `just compile`) fails on "the table to resolve the related target" on the scenario as it
   is on `main`, and passes with the change of section 5.1. Both runs' last lines go in the PR body;
   the patch is then reverted and `git diff` shows only section 5.1.
2. The same command without the patch passes (the scenario still proves its fix: the precondition
   and the warning steps run unchanged).
3. `just check` and `just preflight` pass (on Windows, its static and security stages; the real
   VS Code jobs, where the full sequence runs this replay, run on the push to `main`, or on the
   branch with `gh workflow run ci.yml --ref <branch> -f heavy=true` if the Chief of Staff asks).

## 7. Files

- Changed: `test/integration/realInput/qa210Replays.ts`; `test/integration/realInput/harness.ts`
  only if a `refreshPreview()` helper is added there.
- Read, unchanged: `src/core/frontmatter/stemIndex.ts`, `src/core/frontmatter/fileLinks.ts`,
  `src/session/hostEvents.ts`, `src/session/previewManager.ts`, `src/host-vscode/activation.ts`,
  `test/integration/realInput/common.ts`, `test/integration/realInput/run.ts`.

## 8. Questions for the Chief of Staff

- Q1: which fix of I2? Recommended: force a re-render inside the `waitFor` (with an optional
  event wait first, "both"), because only a refresh passes a delay injected in the extension's
  listener (section 3.4). "Wait for the event only" is cheaper but cannot meet I3 as written.
- Q2: is the proof of section 6, item 1 (a 3 s `setTimeout` on the stem watcher's listener plus one
  priming render, as an uncommitted patch reported in the PR body) what I3 means, or should the
  delay become a committed test hook (an environment variable read by `watchStemRoot`), which would
  touch `src/` and so need an SwRS?
- Q3: section 3.3 shows that a user who creates the missing target of a stem link outside the editor
  keeps seeing the link unresolved in the open preview until its next render. File it as a separate
  CR (re-render the previews whose links depend on an invalidated root), or leave it?
