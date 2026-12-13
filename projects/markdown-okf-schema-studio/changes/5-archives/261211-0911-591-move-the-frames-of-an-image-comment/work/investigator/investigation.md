# CR-591 investigation (before round 1)

Worktree `C:\Users\gaeta\Projets\markdown-okf-schema-studio.worktrees\batch-14-CR-591` at `b2fce848` (CR-590's head, CR-589 included). Read only. Nothing was run: no build, test or check.

## 1. Reused from CR-589 and CR-590

From CR-589 (`src/page/modules/codeRetarget.ts`, 483 lines):

- Message `previewCommentRetarget`, hook `retarget` in `src/page/runtime.ts` (~206-215), result kind `retarget`, `src/session/pageMessages.ts` entry. Only the target type widens.
- The module shape wired in `commentThreads.ts:137`: `shown(thread)` (optimistic override), `pending`, `alert`, `dismiss`, `result`, `cancelDrag`, `opened`/`closed`, the 15 s no-answer timeout, the swallowed click after a drag, `pointercancel`/blur.
- Share the send/answer state (pending, timeout, alert, result) between code and image retarget instead of copying it. `result()` must reach whichever sent, and `pendingFor` (Reply, Resolve, Delete wait) must cover both.
- Host: `planRetarget` (`inFileFormat.ts:173`) already replaces or inserts `<target>` and keeps the block's EOL; widen it to `ImageTarget`. `changeDocument` and `editDocument` give one undo step, open edit and read-only. `answer()` gives comments-off.

From CR-590:

- `imageDrawing.ts`: `toNative` (:307), `dragged` (:294), `DRAG`=3, `SMALLEST`=8, `round`. Not exported: move the geometry to `imagePictures.ts` (208 lines) and use it from both.
- `imagePictures.ts`: `nativeSize`, `drawnArea`, `frameArea`, `inSight`, `shownVariant`, `onePerPicture`, `watchPictures`.
- `imageOverlay.ts`: boxes keyed `thread/picture/frame`.
- `imageTarget.ts`: `isImageTarget`, `MAX_IMAGE_FRAMES`. `isImageTargetRequest` cannot be reused (needs `line`/`endLine`, rejects a frame outside the native size).
- `imageComments.ts`: `ShownAddresses`, `shows`/`isRequested`, `writtenAddress`, `readShownPictures`.

## 2. Files and the smallest change

Page:

- New `src/page/modules/imageRetarget.ts`: move, 8-grip resize, remove, draw on the open thread's picture, override, send. Work from native values (stored frame plus client delta times native/drawn), never from the box rectangle: the overlay clips boxes to what is in sight.
- `imageOverlay.ts` (152): take the open thread's id; add grips and remove controls to its boxes; a frame index on each box; a redraw of the overlay alone for the live drag (codeRetarget's `replace()` re-runs the whole placement on each move; avoid it here, SwRS-223/224/231).
- `commentPlan.ts` (:379-390) and `commentPlacements.ts`: expose the pictures a thread can take frames on. For a not-found thread this is every picture between the markers, while `framed()` returns only the ranked one when it exists. For a whole-image thread it needs the host flag below (a figure caption yields text pieces, so the DOM cannot decide).
- Do not reuse `takesFrames` (`imageDrawing.ts:99`) as is: its footnote `followsText` and `anchorOf` tests belong to creation.
- `imageDrawing.ts` (:317): with a popover open it must start no new-comment gesture. Today it already skips saved boxes, but a press on a bare picture still starts one.
- `commentThreads.ts`: wire the module; `pressOutside` (:569) must exempt the framable pictures, grips and remove controls, and must count another thread's frame as outside (today every holder is exempt, so a drag from it leaves the popover open; a click on it must still open that thread); `toggle` (:449) per section 4; `placeAgain` (:316) and Escape cancel the image drag.
- `commentThreadData.ts` (`sanitize` copies known fields only): the new flag.
- `reviewCommentStyles.ts`: grips, remove control, edited-frame outline, a dragging state. Do not reuse `data-okf-grip-dragging` unchanged: it forces `cursor: ew-resize !important`.

Protocol and host:

- `pageToHostMessages.ts` (~425), `pageToHost.ts` (~390): union of the code target and a new image retarget type with its validator (no `line`/`endLine`, no containment).
- `hostToPage.ts` and `documentComments.ts` `postedDocumentThreads`: flag "markers wrap exactly this one picture and nothing else".
- Core rule for that flag (host refusal and page): today pictures are counted only when a block holds `<target` (`inFileSource.ts` `parseThreadSource`), and `findRetargetable` needs markers on their own lines, while image markers can be inline. Cheapest candidate: for an anchored thread with no target, parse only the slice between its markers (one image, linked image, `<img>`, `{image}`, `{figure}` or `svg` fence); handle reference-style images and container prefixes. Counting pictures of the whole document for every target-less thread costs every render.
- `imageComments.ts` (132): `planImageRetarget`. The page sends the element's `src` (a webview address); match with `isRequested` against the picture of the rank; keep the stored `src` for a found target, write `writtenAddress` for a new one. `documentComments.planCodeRetarget` already refuses image threads.
- Untouched frames: `serializeImageTarget` writes from numbers (`10.50` would become `10.5`). The planner must pull the stored `<frame .../>` substrings (they may span lines or share one) and reuse them, matching by the four values, each stored one used once.
- `comments.ts` `handleRetarget` (:706): branch on `target.kind`; factor the `addresses` object out of `handleCreate`.

Docs: `docs/user/review-comments.md` (~299-349, drop "Moving, resizing ... comes later"), `CHANGELOG.md`, `.agents/glossary/common.md` "Grip", SwRS (new, and 054, 228, 230, 218, 021, 243/244, 249, 251), `requirements/tiers/log.md`.

### Ratchet (800 `src/`, 1500 `test/`; the baseline is empty, so no file may pass its limit)

| File | Lines |
|---|---|
| `src/session/features/comments.ts` | 719 (81 free: only the branch goes here) |
| `src/page/modules/commentCompose.ts` | 675 (no change expected) |
| `src/page/modules/commentThreads.ts` | 638 (wiring only) |
| `src/core/protocol/hostToPage.ts` / `pageToHostMessages.ts` | 610 / 537 |
| `test/visual/scenarioDefinitions1.ts` | 1474 (26 free: add nothing there) |
| `test/visual/scenarioDefinitions2.ts` | 1415 |
| `test/visual/capture_comment_checks.py` | 1291 |

New tests go in new files (`test/page/modules/imageRetarget.test.ts`), new scenarios in `test/visual/imageFrameScenarios.ts` (plus their line in `scenarioIds.ts`). Markers: at most 3 ids per block (`check:markers`).

## 3. Risks

- CSS is pinned: `test/core/preview/commentStyles.test.ts` holds the length 30924 and the SHA-256 of `COMMENT_CSS`; the new digest also changes `.secrets.baseline` (as commit `0c1d79a9`), or the security job fails. `commentContrast.test.ts` reads the same CSS.
- An existing CR-590 test asserts the old rule: `test/page/imageFramesShownInChromium.test.ts:163` ("With the popover open, a drag draws nothing", on the thread's own picture, SwRS-249#S7). It must change with the SwRS.
- The popover is placed from the clicked frame box (`position`, `floatingTop`) with `z-index` 50 over frames at 4: it can cover other frames, grips and the area to draw on. Recommendation: for a thread being edited, place it against the picture. It also re-places on the first holder after a re-post.
- Overlap: boxes rank smaller on top. Keep that order (the specification wants another thread's frame pressable) and put only the grips and remove controls above all frames.
- Holders change under an open popover: a whole-image thread loses its `<img>` mark when its first frame is sent, and gets it back on a refusal; a not-found outline becomes frames. The override must set `targetNotFound` false and `image` to the new rank.
- A picture inside a link: the click after a drag must be stopped before `intercept` and the link; a plain click stays as today. Edit mode: check a press on the picture opens no block editor.
- One change in flight: ignore new drags while pending, else the second send compares against a stale target.
- Included content, open block editor, comments hidden: no grips.
- CR-586 and CR-588 change the same modules and docs; new SwRS ids need `just requirements-ids-check`. `move-a-text-comment-edges` stacks on top and may reuse the grip styles.

## 4. Questions only the user can answer

None. One reading for the Driver to settle and list under "Autonomous decisions": today a click on the open thread's own holder closes the popover (`toggle`, SwRS-021). The holder is a frame, but also the `<img>` of a whole-image thread and the outline of a not-found one. Recommendation: a click on one of its frames keeps closing it ("does nothing new"); a click on its framable picture outside frames, `<img>` or outline included, leaves it open (decision 24); Enter and Space keep toggling.

## 5. Evidence plan

Kind of change: new pointer behaviour in the preview, plus one host write. Render HTML unchanged.

Scratch, under `C:/Users/gaeta/Projets/gsemet-foss-planning-surface/projects/markdown-okf-schema-studio/changes/4-batch/2-actives/591-move-the-frames-of-an-image-comment/work/scratch/`: `driver/`, `coder/`, `verifier/`, `inspector/`, `investigator/`. Screenshots and logs for the PR go to `work/verifier/evidence/` (pull-request guideline, "Screenshots in the PR").

| Cell of "Evidence" | Proof and flow | Who, scratch |
|---|---|---|
| Edit plan | `test/core/comments/` (extend `retargetPlan.test.ts` or new): exact bytes for move, remove, add, insert, rank and `src` change, `picture="svg"`, `10.50` kept, CRLF, invalid block untouched | Coder, `coder/` |
| Message | `test/core/protocol/pageToHost.test.ts`: each malformed field dropped, older revision and out-of-size frame accepted | Coder |
| Page | `test/page/modules/imageRetarget.test.ts`, every bullet of the specification; real-layout cases (8 px stop, 5x5 frame, press rules, linked image, edit mode) in `test/page/imageFramesShownInChromium.test.ts` | Coder |
| Real Chromium | Same move at 70 %, 200 % and each width mode on SVG file, PNG, inline SVG and the `width`-option image of `107-image-frames`, comparing the posted native frame. Put it in `capture_image_frame_checks.py` (it has the zoom and width loop), not in `capture_comment_checks.py`; `FRAMES_MESSAGE` has one saved thread, so add threads for the other three pictures. `npm run visual:render`, then `uv run --no-sync --group docs python test/visual/capture.py --scenario review-annotations/v45-image-frames-native-size-light-900` | Coder; Verifier reruns, `verifier/` |
| Host | `test/session/` (new file on `commentHarness.ts`, memory store): the four writes with one undo each, not-found replaced, untouched outside frame kept, every refusal with its text | Coder |
| Real VS Code | Extend `test/integration/realInput/imageFrames.ts` (a new name also goes in `test/shared/realInputNames.ts` and twice in `run.ts`): two frames, drag one, remove the other, file and image line checked, one undo; change the address, draw, mention gone. CI only: `gh workflow run ci.yml --ref <branch> -f heavy=true`, run URL and job result as evidence | Coder writes; Driver dispatches; Verifier reads |
| Visual (before/after) | New scenario in `imageFrameScenarios.ts`: `45-review-threads`, `t_visual07`, popover opened by a click on a frame, `commentsEnabled: true`, light and dark. Before: the same page action on a detached worktree of `b2fce848` (popover, no grips). After: head. Shows grips, remove controls, popover not hiding them | Verifier, `verifier/`, images to `work/verifier/evidence/` |
| Performance | SwRS-223/224/231 tests in `just preflight` and the CI `perf` job of the heavy run | Verifier |
| Requirements, gate | `just requirements-lint`, `just requirements-update`, `just requirements-ids-check`, `just check`, `just preflight` (on Windows: static and security stages only; the visual and integration proof is CI's). Logs kept | Coder, then Verifier |
| Review | Inspector reads the diff against specification and rules | `inspector/` |

Cannot be shown: pointer feel and live following in a still image (covered by the Chromium and real VS Code assertions); the single undo step in a screenshot (the integration test's assertion). No screenshot may show the user name or a home path: use the fixture pages, not a VS Code window title.
