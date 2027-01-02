# CR-756: the two red heavy tests

cause 1 (`comment-anchors`): test defect. It sends `undo` / Ctrl+S just after opening a side preview, and both
  are routed by focus, which the new preview webview can take back. Exposed by 20fbd9c68 (faster first render).
cause 2 (`fm-001-s2`): test premise. No requirement promises "before the next render"; no product fix.
open:
- "The exact focus path": not observed (no focus trace in the CI log or artifacts).
- "Undo and the group unlock": either thief possible for the undo case; not told apart.
- "No local run": nothing reproduced or tried; real VS Code was ruled out.
verdict: not the Mermaid label edit (370fe8d91, 3212fe163); no product defect found.

## 1. `integration (1)`, `comment-anchors`

### Reproduction

No local one (real VS Code forbidden here). In CI, about 7 runs in 19:

    gh workflow run ci.yml --ref <branch> -f heavy=true
    gh api --allow-escape-sequences repos/gsemet/markdown-okf-schema-studio/actions/jobs/<job>/logs

### Evidence

- `evidence/comment-anchors-ci-failures.txt`: 8 failed attempts, 5 on the undo and 3 on the save.
- First seen on 12-29 10:50 (CR-742 branch, the change that became 20fbd9c68). None before, from 12-21.
- Red at f14a3f46, before both Mermaid commits, and on CR branches. So they do not matter.
- Green job 163939458647 and red f14a3f46: same VS Code 1.151.1 and runner image. The step is 8.9 s green.
- Save failures end 22.1 s into the step: Ctrl+S went out about 2 s after it started. Typing just before
  worked. No `handleSaveError` for this fixture: the save was not refused, it was not made.
- The integration artifacts hold no focus trace and no screenshot of this step.

### Mechanism

- `test/integration/commentAnchors.test.ts:90` presses Ctrl+S, `:173` runs `undo`. Both follow the focus,
  not `undoDocument` / `document`. Both waits that time out are the effect of these two calls.
- The preview opens with focus (`src/host-vscode/activation.ts:434`, no `preserveFocus`). The test moves
  to the editor at `:74` / `:172` as soon as the host knows the threads.
- VS Code's webview takes focus late. Read in the local VS Code 1.151.0 (CI runs 1.151.1): `focus()` marks
  the webview focused at once, even while it initialises (`focusOnReady`, queued messages); the webview
  reports `did-focus` / `did-blur` by polling every 250 ms; `undo` goes to a webview marked focused when no
  editor or text field has DOM focus.
- The repo already states it for these two commands: `test/integration/commentWrite.test.ts`, "files.save
  and undo act on the focused editor group, and a webview reports its focus late: it can take the group
  back after showTextDocument".
- 20fbd9c68 starts the first render at once and no longer waits for the column lock
  (`activation.ts:446`, `previewManager.ts:450`). Threads and highlights now arrive while the webview is
  still settling, so the test acts inside that window. Correlation and code reading, not an observed trace.
- A second thief for the undo only: the step before (`leavesTheCommentsFileAlone`, `:147`) closes its
  preview without `previewGroupUnlocksSettledForTests()`; the group unlock then runs focus commands for up
  to 1.7 s (`src/host-vscode/groupLock.ts:45-52`). For the save this is excluded: `myst-blocks` ends with
  the shared `closeAllEditors`, which waits.
- Product: a writer cannot act within that window in practice, and the panel taking focus on open is
  unchanged. Nothing to fix in `src/` for this failure.

### Place to fix (test only, not done)

In `commentAnchors.test.ts`:

1. After each `disposeActivePreviewForTests()` / close (`:111`, `:125`, `:147`, `:180`), await
   `previewGroupUnlocksSettledForTests()`.
2. In `placesAThreadAgainAfterAnUndo`, wait for the page highlight (`waitForHighlights(page, ["beta"])`,
   needs `page` passed in) before leaving the preview, so the webview has loaded and taken its focus.
3. One helper for `:90` and `:173`: show the source editor, wait until `activeTabGroup.viewColumn` is 1 and
   the workbench `document.activeElement` is inside `.monaco-editor` (as `lifecycle-sync.acceptance.ts:149`),
   act, and if the effect is absent after a short moment, focus and act again, inside the same 20 s.
   Effect: `!document.isDirty`; the row back in the buffer. Point 3 is needed: the save failed after the
   highlights were already shown, so waiting for the page alone does not cover it.
4. Put `activeTabGroup.viewColumn`, `panel.active` and the focused element in the timeout message: a next
   red then names the thief (the open points above).

No assertion changes and no timeout is raised. Do not replace Ctrl+S by `document.save()` as the fix.

## 2. `acceptance (frontmatter-schema)`, `fm-001-s2-changed-value`

Diagnosis: CR-753's `work/debugger/diagnosis.md`. Only the choice of fix here.

- StRS-MDOKFSTUDIO-FM-001: "refresh it in place after an edit"; path S2: re-analysed 300 ms after the last
  change, table replaced. SwRS-MDOKFSTUDIO-FM-011: replaced on the open page "without reloading it"; S5
  lets the 300 ms refresh and the render both need the same revision. Neither promises an order with the
  render. "Before the document is rendered again" is a premise of the test (and of its comment and title).
- So: test fix, not a change of `FRONTMATTER_DEBOUNCE_MS` or of the render debounce.
- Best fix keeping the assertion `seen.render === before`: hold the next render, edit, wait for the new
  value, assert, release, wait for the render. It needs a test hook, after the precedent of
  `holdBlockEditAppliesForTests` / `holdLinkEnrichmentForTests` (`src/host-vscode/testHooks.ts:304-326`).
- Hold the build's start (`src/core/render/buildQueue.ts`), not the renderer: whether the table is still
  patched while a build is already running is not checked. CR-753's `probe-extra-render.cjs` can check it
  without real VS Code.
- The bench twin `test/walks/frontmatter.test.ts` "FM-001 S2" has the same premise: hold it the same way.
- A slower fixture is not a fix: it stays a race. Dropping the render-identity assertion would weaken it.

## Seen, out of scope

f14a3f46 also had `integration (2)` red on `real-input` ("the preview to show second.md"), which the spec
leaves out.

Checks: none run (no file of the worktree changed).
