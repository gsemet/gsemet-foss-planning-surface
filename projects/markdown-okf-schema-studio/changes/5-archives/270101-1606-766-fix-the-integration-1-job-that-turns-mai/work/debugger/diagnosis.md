# CR-766 diagnosis: two test races, not a PR #937 regression
cause: stock-coexistence: the delayed Open With joins the side preview's undelayed shared render. tall-block-scroll: an unguarded read of a webview frame that was replaced.
open: which frame was replaced (tall-block-scroll); no local or CI reproduction run
- not proved, "tall-block-scroll": old preview's frame, or a second page of the new panel.
- not proved, "Reproduction": nothing was run; the evidence is the CI logs and the code.

## Verdict per failing test
| test | flaky race | PR #937 regression |
|---|---|---|
| stock-coexistence | yes (test defect) | no: same message at 8ac1a7054 (run 53135000943), before #937 |
| tall-block-scroll | yes (test defect) | no: see below |

`git diff 25884c7ae..e4756f3cd` changes nothing in `src/session`, `src/host-vscode` or `test/integration`. It changes five page edit-action modules and `fastMystToHtml.ts` (where a `mystTarget` label lands). Neither failing test edits through those actions at the failing point, and the tall-block fixture has no label.

## stock-coexistence
Evidence (`evidence/integration-1-step-lines.txt`):
- the test sets `setRenderDelayForTests(2_000)`, then requires the new preview not to be ready (`test/integration/stockCoexistence.test.ts:234-244`);
- the failing steps lasted 1732 ms and 1692 ms in all, less than the delay: the ready result cannot have been delayed. The passing step (a1) lasted 3076 ms.
- state at failure: `preview-other.md`, `requestId` 1 (a new session), `phase` ready; `status` pending (8ac1a7054) or success (a2), that is, before or after the page was shown.

Chain:
1. `showTextDocument(otherDocument, Two)` (line 227) makes the side preview, which follows the active editor, switch to `preview-other.md` and render it (`hostEvents.ts` `onActiveDocumentChanged` -> `previewManager.switchDocument`). No delay is set yet.
2. `vscode.openWith` on the same document creates a session whose build goes through `manager.sharedRenders.acquire` (`sessionFactory.ts:127`) with the same key.
3. `SharedRenders` lets it join a finished render for 250 ms (`sharedRenders.ts`, `SHARED_RENDER_WINDOW_MS`).
4. The delay lives inside `renderPreviewDocument` (`renderPipeline.ts:425`), so a joined finished render is never delayed.

It fails when the side render ends before line 234 and the new build starts within 250 ms; otherwise it passes. The product behaviour is intended (SwRS-MDOKFSTUDIO-WORK-059); only the test assumes its render is its own.

Fix: give the delayed Open With a document that no other preview renders (a new fixture, e.g. `preview-delayed.md`, opened with `openTextDocument` and `openWith` only, never shown in a text editor, so the side preview does not follow it). Keep `otherDocument` for the follow assertions. Adjust the asserted heading. This removes the join by construction. Moving the delay above line 227 would also work but keeps the two previews coupled.

## tall-block-scroll
Evidence (run53152590336-a1.log): `locator.getAttribute: Frame was detached`, thrown from `openPreview` <- `openTallBlockEditor` <- the first case, 693 ms after the step started.
- `test/integration/tallBlockScroll.test.ts`, `openPreview`, wait "the rendered preview": `liveFrame(page)` is caught, `frame.locator("html").getAttribute(...)` is not, and `waitFor` rethrows. A webview that replaces or drops its frame between the two calls fails the test at once.
- The wait passes on `phase === "ready"`, which comes before the page is shown (the 8ac1a7054 state above shows `ready` with `status` pending), so the frame read may not be the final one.
- The next waits ("edit mode", and `sample()`) call `liveFrame` and read unguarded too.
- Same class as e5a8b1106 (find-in-preview), which fixed only that file.

Fix, at the cause:
- wait for the page of the current render before reading a frame: `status === "success"`, `shownRequestId === requestId`, `webviewReady`, and the frame's `data-sphinx-preview-document-id` equal to the opened document (this excludes a previous test's closing preview);
- treat a replaced frame as "not yet" in the existing poll: move `REPLACED_FRAME` and the tolerant `waitFor` of `findInPreview.test.ts` to one shared helper (`test/shared/`, no vscode import) and use it in both tests. Any other error still throws; no timeout changes.

## Small test
A unit test in `test/build/` of that shared helper: a predicate that throws "Frame was detached" once and then returns true resolves; another error is rethrown at once. For stock-coexistence the corrected step is the test.

## Reproduction (not run)
- CI, as the brief asks: `gh workflow run ci.yml --ref <branch> -f heavy=true`. Run 53155451137 (e4756f3cd) was queued at 15:00 UTC; not waited for. One green run would not disprove either race.
- Forcing stock-coexistence: before line 234, wait until the side preview has shown `preview-other.md`, then open within 250 ms: expected to fail every time.
- Local form: `just ci-integration "1"`.
