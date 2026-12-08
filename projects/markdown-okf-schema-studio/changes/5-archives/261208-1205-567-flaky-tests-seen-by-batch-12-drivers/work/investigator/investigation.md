# CR-567 investigation (read only; no test was run)

Paths are relative to the worktree. VS Code 1.149.0 sources: `../scratch/vscode-1.149.0/`. Node v24.22.2 source: `../scratch/node-src/node_file.cc`.

## Verdicts

| Item | Test | Cause | Change |
| --- | --- | --- | --- |
| 1 | trust-001-s1-restricted-edit | SHOWN: test fault (VS Code source; race not reproduced) | fix the wait |
| 2 | previewEditing, link open | SHOWN in code: test race (that run's log cannot confirm it) | fix the test |
| 3 | stockCoexistence, lines 228/229 | NOT SHOWN | diagnostics only |
| 4 | clip-kit inTemporaryFolder | not shown by a log; code matches the spec's mechanism | retry on removal |
| 5 | commentInContainerInChromium | NOT SHOWN | diagnostics and fill timeout |

All five are test-only. No `src/` change, no SwRS change.

## 1. Restricted save: test fault

File: `test/integration/acceptance/trust-security.restricted.acceptance.ts`, lines 57-64. The wait accepts `!isDirty && getText() === expected`, then line 64 reads the disk once.

Why `isDirty` can be false on a modified, unsaved document:
- `mainThreadDocuments.ts` line 115: `ModelTracker` sends `$acceptModelChanged(uri, evt, textFileService.isDirty(uri))` from its own content listener.
- That listener is added inside `createModel` (`modelService.ts` 440-451 fires `onModelAdded` synchronously).
- `textFileEditorModel.ts` adds its listener, the one that calls `setDirty(true)`, only after `createTextEditorModel` returns (about 655-690).
- So for the first edit of a clean document, the extension host receives the new text with `isDirty: false`. `dirty: true` follows in a second message (`$acceptDirtyStateChanged`).
- The 25 ms poll can pass between the two messages, before the save has written the file.

The typing (25 ms per key) stays under the 400 ms autosave, so the edit made at Ctrl+S is the first from clean.

Product path, read, no fault found: `blockEditor.ts` `saveDocumentFromKey` (513-527) posts the pending text, then `previewSaveRequest`; `editWaits.ts` `saveDocument` (69-80, SwRS-LIFE-173) waits until nothing is pending or applying, then saves.

Smallest change (this file only):
- Register `onDidChangeTextDocument` (version, isDirty, number of content changes) and `onDidSaveTextDocument` listeners for this URI before typing; dispose them in the `finally`.
- Add the disk text to the waited state; pass only when `!dirty && text === expected && disk === expected` (20 s default of `waitForState`; its message prints "Last seen", so the disk text is named).
- Record the disk text when the wait passes; on failure print the sequence and `document.version`.
- Keep the final assert and the `@accepts_req` marker.

`test/integration/saveKey.test.ts` line 58 has a similar wait but reads no disk and checks again 800 ms later: leave it.

## 2. previewEditing link open: test race

The link path does NOT wait on the stem-index walk. `src/session/features/links.ts` `handleLink` (216-322) waits only `settleHostEdits` (bounded, 1.5 s), then realpath/stat, open, show.

The race, in `test/integration/previewEditing.test.ts`:
- `stepEditLock` ends with `detachedFinalSaveEnds` (`detachedSaveWindow.ts`), which returns when `blockEditOpen === false`. The final save then starts an immediate re-render (`blockEdits.ts` `completeActiveBlockEdit`, 285-330), which nothing waits for.
- Line 1283 sends `previewLink` with `currentContext(document)`: it returns the queued build's `requestId` and checks only URI and version.
- The host gates `previewLink` on the SHOWN stage (`pageMessages.ts` line 52, `previewManager.matchesCurrent` 170-186). A mismatch is dropped with no message for this type.
- The 5 s wait then times out.

A real page sends the request id it shows, so the product behaviour is right.

Smallest change: `await waitForCurrentPreview(document);` right before the send at line 1283, after the `writeFileSync`. The file is 1315 lines (limit 1500).

## 3. stockCoexistence: not shown

`test/integration/stockCoexistence.test.ts` lines 219-229.
- Can `openWith` resolve before the new editor is the active preview? Normally no: `webviewEditor.setInput` awaits `input.resolve()`, which awaits `$resolveCustomEditor` (`mainThreadCustomEditors.ts` 322), and creating a session makes it active (`previewManager.ts` 135-137). NOT verified: the editor-group layer above `setInput` (cancelled or superseded open).
- Candidate A: the active preview is still an earlier one (`documentUri` would be `preview.md`).
- Candidate B: the new session joined an undelayed shared render of `preview-other.md` started by the following side preview (`sharedRenders.ts`, 250 ms join window; the test delay is applied at the end of a render).
- Ruled out by reading: the side preview's later switch replacing the active session. `switchDocument` replaces only when the resource root or restricted reads change (`previewManager.ts` 604-610), and both fixtures share a folder.

Smallest change: assert messages on lines 228 and 229 printing `documentUri`, `phase`, `status`, `requestId` of the active preview and the custom editor tabs (URI, `isActive`). `documentUri` separates A from B.

## 4. clip-kit temporary folder

`docs/demo-video/clip-kit/lib/scenarioRepository.test.mjs` line 31: `rmSync(folder, { recursive: true, force: true })`, no retry, on a folder git wrote to.
Smallest change: add `maxRetries: 5, retryDelay: 100`.
Note from the Node 24.22.2 source: the pause is effective on Windows (`Sleep(i * retryDelay)`); on Linux and macOS it is `sleep(i * retryDelay / 1000)` in whole seconds, so these retries are immediate there. The reported platform concern is Windows; do not claim a pause elsewhere.

## 5. Comment compose box

`test/page/commentInContainerInChromium.test.ts` `saveComment` (51-58): the click has `TIMEOUT_MS`, `page.fill` at line 53 uses Playwright's 30 s default. The page's compose-box code was not investigated for a cause.
Smallest change: pass `{ timeout: TIMEOUT_MS }` to `fill`; on failure of `saveComment` add the selection text, whether `[data-okf-comment-create]` and the compose box exist and are visible, and the types in `window.__posted`; rethrow the original error. Keep the `@tests_req` markers.

## Risks

- No product size or measured value changes, so nothing is derived from an old value.
- Item 1: if the new wait times out with a clean document and a stale disk, that is a product bug the old test hid; report it, do not relax the wait.
- Item 2: `waitForCurrentPreview` has a 5 s bound and also requires valid links in the page; the file write must stay before it so `currentContext` is read right after the wait.
- Diagnostics must not replace the original failure: collect them inside their own try/catch.
- `just ci-stress` covers none of these tests (`test/shared/stressPlan.ts`): repeats for items 1 and 2 cannot come from the stress job as it stands. Changing the stress plan is out of scope.
- Local real-window runs on Windows were not tried here.

## Questions for the user

None. `../../02-answers.md` settles the proof level and sends the `/tmp` stem-index walk to the inbox.

## Evidence plan

Kind of change: tests only. Nothing to screenshot.

| Item | Before | After | Technique |
| --- | --- | --- | --- |
| 1 | event sequence showing the first change with `isDirty: false` while the old wait would read it | same sequence, wait passes with disk equal to expected | print the sequence once with an uncommitted log line; 20+ repeats of the step by an uncommitted loop (`npm run test:acceptance -- --group trust-security`) |
| 2 | with `setRenderDelayForTests(2000)` set before `detachedFinalSaveEnds` ends the editor (reset to 0 after), the link step times out without the added wait | the same forced run passes with it | local, uncommitted; then 20+ repeats of the link segment by an uncommitted loop |
| 3 | - | the new messages, quoted from one forced failure | invert the expected value locally, uncommitted |
| 4 | - | `just clip-kit-test` passes on Windows | command output |
| 5 | - | the new diagnostics, quoted from one forced failure; Chromium page tests pass | hide or rename the compose selector locally, uncommitted |

Then: one green heavy run (`gh workflow run ci.yml --ref <branch> -f heavy=true`) with the trust-security acceptance shard and the three integration jobs; visual jobs or local Chromium page tests; `just preflight`. The PR has one line per test: fixed, or diagnostics only.

If the forced run of item 2 does not fail without the wait, or a local window cannot run, the PR says so and the repeats are not claimed.

Cannot be shown: that the original CI failures were these races (items 1 and 2), and any cause for items 3 and 5.
