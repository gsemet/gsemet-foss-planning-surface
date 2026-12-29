# Faster first preview in a large workspace, rendered in the worker

## 1. Goal

A reader who opens the first Studio preview of a window, in a large workspace, sees the document much
sooner than today. Nothing else changes: same page, same edits, same file access rules. Every render
stays in the render worker, so a render that hangs can always be stopped.

The owner asked for a load 10 times faster. The first implementation came close, but only by rendering
small documents in the extension host, which cannot be stopped. That part is removed. The gain will be
smaller, by an amount nobody has measured yet. This change measures it and reports it, whatever it is.

## 2. Starting point

Commit `37832cd3a7c7346152c50dfab8f4e9d08c45cc65`, local branch `t3/neon-10x-cold-load-of-t3code`, not
pushed. It is one commit on top of `b554c895`. Bring it onto the current `main`, then apply section 3.
Write the commit messages anew by the project's rules; do not copy the `Assisted-by:` line of that
commit.

Its figures, cold, medians, to the first contentful paint:

| Preview | Before | With that commit |
| --- | --- | --- |
| Side preview | 4.71 s | 0.93 s |
| Studio tab (custom editor) | 10.7 s | 0.93 s |

The gain of the Studio tab is 11.5 times, or 6.5 times against the fastest earlier run. These figures
include the direct render, so they do not hold for this change.

## 3. What changes

### 3.1 Remove the direct render

In `src/node-services/renderWorker.ts`, remove everything the commit added for it:

- the options `inlineWhileWarmingMaxChars` and `warmAfterInlineDelayMs`;
- `canRenderInlineWhileWarming`, `scheduleWarm` and the delayed start timer;
- the counter `inlineWarmupRenders`.

In `src/host-vscode/vscodeHost.ts`, `createWorkerRenderer()` takes no option again. Remove the two tests
of `test/node-services/renderWorker.test.ts` that check the direct render.

A render asked while no worker is ready waits for the worker, whatever the size of the document. This
holds on the first load and after the worker stopped for idleness.

The existing fallback stays: when no worker can start, or after three worker deaths in a row, renders
run in the extension host (`SwRS-MDOKFSTUDIO-WORK-004`, S3).

### 3.2 Start the worker as early as possible

The commit removed `host.previewRenderer?.warm()` from `ensureServicesStarted()` in
`src/host-vscode/activation.ts`. Put it back, and make it the first thing that the first preview does:

- before `preloadMystEngine()`, the watchers and the diagnostics;
- on all three ways in: `openPreview`, `resolvePreviewEditor` and `deserializePreviewPanel`;
- before the side preview's panel is created, and before the first render is asked.

The worker does not start when the extension activates for a Markdown file alone.
`SwRS-MDOKFSTUDIO-WORK-001` (S2) and `StRS-MDOKFSTUDIO-WORK-009` keep the engine, the watchers and the
diagnostics off until the first preview, and the notes of `WORK-004` say the same of the worker. See
question 1.

If the time until the worker is ready still dominates, the coder may shorten that start (what the worker
loads, and what competes with it in the extension host), if the output stays identical and the
measurements show a gain.

### 3.3 Keep the other gains

| Gain of the commit | Files | What must stay true |
| --- | --- | --- |
| Inline code alone no longer loads the syntax highlighter | `src/core/render/mystRenderer.ts`, `highlight.ts` | Every block that `CODE_BLOCK` matches is still highlighted, numbered and labelled |
| The common places of `conf.py` are checked together | `src/core/myst/confLocator.ts` | Still used only when exactly one exists |
| The first render skips the typing delay | `src/session/previewManager.ts` | Later edits keep the delay |
| The pending page is written once, not at each phase | `src/session/features/rendering.ts` | An error or missing-source page still replaces it |
| The first render does not wait for the group lock | `src/host-vscode/activation.ts` | The group is still locked when the command completes, and a failed lock is reported as today, never as an unhandled rejection |
| A theme change on a page without a diagram reads no style | `src/page/modules/diagramRuntime.ts` | A diagram added after the change is drawn in the current theme |
| The operating system's user name is read once | `src/node-services/paths.ts` | Same name |
| Files are read by Node, not through the VS Code file API | `src/host-vscode/vscodeHost.ts` | Section 3.4 |

One item is **not** kept: the watch per folder in `src/host-vscode/workspaceSettingsFiles.ts`. The commit
describes it as non-recursive, but it is not. In VS Code 1.151 (`extensionHostProcess.js`,
`ensureWatching`), a `RelativePattern` that contains `/`, as `.vscode/settings.json` does, asks for a
recursive watch. The plain string `**/.vscode/settings.json` that `main` uses asks for no watch of its
own. So this item adds a request instead of removing one: keep the file as it is on `main`, and remove
its test from `test/host-vscode/fileFacts.test.ts`. This was read in the code of VS Code, not measured.
See question 2.

### 3.4 File reads: same checks, same behaviour everywhere

The commit makes `stat`, `readFile` and `readDirectory` of `createVscodeFileSystem()` ask Node first.
They ask `workspace.fs` only when Node fails with anything but "not found".

- **Checks.** Only the way the bytes are read changes. Every check made before a read stays, in the same
  order: resource roots, real path and symbolic links, regular file, size limits, Restricted Mode
  (`src/core/security/resource-policy.ts`, `src/session/features/comments.ts` and the other callers). No
  caller gets around the `FileSystem` port, and no refusal becomes a read.
- **Errors.** A missing file still satisfies `isFileNotFound`. Any other failure still does not: the
  comments of a file that cannot be read must not be taken for "no comments".
- **Remote workspace.** The manifest has no `extensionKind` and no `browser` entry, so the extension
  normally runs on the machine that holds the files. Node reads the same disk as `workspace.fs` there.
- **Virtual workspace.** A document that is not a `file:` one has no path (`src/host-vscode/documents.ts`)
  and gets no preview. That stays. A path that only `workspace.fs` can serve is still read through it. The
  commit does not do that when Node says "not found". So, in a window with a workspace folder that is not
  a `file:` one, "not found" asks `workspace.fs` too. In every other window it is final: asking twice for
  each missing file would lose the gain.
- `readFilePrefix`, the writes, `rename` and `delete` do not change.

### 3.5 Requirements

- `SwRS-MDOKFSTUDIO-WORK-004`: drop the commit's text about the direct render and its two test names.
  The verification notes say that the worker is the first thing the first preview starts, and that a
  render asked before it is ready waits for it. The statement and the scenarios do not change.
- New tests carry `@tests_req` for the SwRS they check.
- `requirements/tiers/log.md`: rewrite the commit's entry to describe what is really delivered. Then run
  `just requirements-update`.

CRs 728 and 729 of the same batch also change `renderWorker.ts` and `WORK-004`. This change leaves the
idle stop alone; CR 729 owns it.

## 4. Measurement

The commit holds no measuring script, and the CR does not record how its figures were made. The new
figures are therefore made for all three versions with one method, on one machine, in one session:

1. `main` just before this change;
2. commit `37832cd3`, as the reference with the direct render;
3. this change.

Method:

- **Cold** means a new VS Code process for each sample, and the first Studio preview of that window. The
  bundle is the packaged one.
- The workspace is a large monorepo and the document a small Markdown file, the same for all runs (see
  question 3).
- Two cases: the side preview and the Studio tab.
- At least five samples per version and case, with the versions alternated so that the disk cache does
  not favour one.
- The time runs from the opening request to the first contentful paint **of the page that holds the
  rendered document**. The paint of the pending page does not count.
- The time at which the worker is ready is recorded too, to show what is left to wait for.

`just perf-campaign --journey open` does not replace this: it opens previews of large generated
documents, several times in one window.

The pull request gives each median, its lowest and highest sample and the ratio to `main`, and says
plainly if the gain is much smaller than the first figures. It names no user, home folder or private
path. No CI limit is added.

## 5. Decisions applied

| Decision | Where |
| --- | --- |
| Keep the worker; remove the direct render (`02-answers.md`) | 3.1 |
| Keep the other gains (`02-answers.md`) | 3.3, with one exception that is not a gain (question 2) |
| Start the worker as early as possible (`02-answers.md`) | 3.2 |
| Measure again, and accept a smaller gain (`02-answers.md`) | 4 |
| Delivered in batch-16 (`02-answers.md`) | For the Chief of Staff |
| A hanging render stays stoppable, on first load and after idleness (request) | 3.1, C1, C2 |
| Existing file checks kept, same behaviour in remote and virtual workspaces (request) | 3.4 |
| The full unit suite runs on the final commit (request) | C10 |

## 6. Out of scope

- Any render in the extension host other than the existing fallback.
- A second worker, or a change to the idle stop.
- A start of the worker at activation for a Markdown file alone, unless question 1 says otherwise.
- Support for documents that are not `file:` ones.
- A new performance limit in CI.

## 7. Questions for the Chief of Staff

1. **How early may the worker start?** This specification starts it with the first preview, because the
   requirements stop there. Starting it as soon as a Markdown file is open as text would hide more of the
   wait, but each such window would pay for a thread that it may never use, and `WORK-001`, `WORK-004`
   and `StRS-MDOKFSTUDIO-WORK-009` would have to change. Is the first preview the right limit?
2. **The settings watch** is left out because the code of VS Code shows it is not a gain (section 3.3).
   Is that accepted, given "keep the other gains"?
3. **Which workspace and document** gave 4.71 s and 10.7 s, and with which method? The branch name
   suggests the `t3code` repository. Without an answer, the new figures compare with each other but not
   with those two.
4. **Is a real remote window needed** (WSL, for example)? The evidence below proves the remote and virtual
   cases with a simulated host and the real local case in VS Code. No remote machine is named in the CR.

## Evidence

- **C1**: a render that hangs on the first load is stoppable. In `test/node-services/renderWorker.test.ts`,
  with a small document and the options that `vscodeHost.ts` uses, a render asked before the worker is
  ready never calls the in-process render. Once the worker has it and never answers, an abort rejects it
  at once and the next render succeeds. The test fails with the renderer and options of `37832cd3`, and
  the pull request shows that failure.
- **C2**: the same proof after the worker stopped for idleness.
- **C3**: `inlineWhileWarmingMaxChars`, `warmAfterInlineDelayMs` and `inlineWarmupRenders` appear nowhere
  in `src/`, `test/` or `requirements/`.
- **C4**: a host test shows, for each of the three ways in, that `warm()` is called once, before the panel
  is created (side preview) and before the first render request. Another shows that an activation with a
  Markdown file alone never calls it. The first fails on `37832cd3`.
- **C5**: each kept gain of section 3.3 has a test of its gain and of its "must stay true" column. The
  tests of the commit are reused where they check it. New ones cover at least: a diagram added after a
  theme change on a page without one, a group lock that fails, and an error page that replaces the pending
  page.
- **C6**: the file checks hold. `test/security/resource-policy.test.ts`,
  `test/security/trustReq.requirements.test.ts` and the comment tests pass with no assertion changed. A
  test through the VS Code host's own `files` refuses a file outside the roots, a symbolic link that leaves
  them, a directory and a file over the size limit.
- **C7**: file reads per host, one test per line:
  - local: Node answers, `workspace.fs` is not asked;
  - local, missing file: `isFileNotFound` is true, `workspace.fs` is not asked;
  - local, access denied: rejected, and `isFileNotFound` is false;
  - remote (simulated): the same results as local, from the disk of the extension host;
  - virtual (simulated), a path that Node does not find and `workspace.fs` serves: its content is
    returned;
  - virtual, a Markdown document that is not a `file:` one: no preview, same message as on `main`.
- **C8**: in a real VS Code window, an integration test compares the port's `stat`, `readFile` and
  `readDirectory` with `workspace.fs` on a file, a directory, a missing path, a link to a file, a link to a
  directory and a broken link. Kind, size, content and "not found" agree; a difference is reported, not
  hidden. Links are skipped, and named as skipped, where the system refuses to create them.
- **C9**: the figures of section 4, for the three versions and the two cases, with every sample and the
  commands or script that made them. They are in the CR's folder, and the summary is in the pull request.
- **C10**: the full unit suite and `just check` pass on the final commit, rebased on `main`, and the pull
  request CI is green at that commit. As CI runs the real-window tests on a branch only on demand, they
  are also run there (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
- **C11**: `src/host-vscode/workspaceSettingsFiles.ts` is identical to `main`.
- **C12**: `just requirements-lint` passes, and `WORK-004` and the log entry do not say that small
  documents render in the extension host.
