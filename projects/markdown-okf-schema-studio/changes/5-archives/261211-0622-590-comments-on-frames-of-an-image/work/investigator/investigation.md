# CR-590 investigation (read-only, base: CR-589 head)

The spec's pointers "question 1" and "question 2" are stale: `02-answers.md` settles them (inline
SVG is `picture="svg"`, found by rank with no `src`; coordinates run from the viewBox top-left).
The worktree has no `node_modules`: run `just dev` first.

## Files, entry points and the smallest change

Pattern to follow: CR-588's code target. No renderer change.

### Core (`src/core/comments/`, pure, shared by host and page)

- New `imageTarget.ts` (beside `codeTarget.ts`): types, frame validation (two decimals, 1 to 20),
  serialize and read of `<frame/>`.
- `inFileFormat.ts`: `serializeTarget` (l.136) takes the union `CodeTarget | ImageTarget`;
  `escapeAttribute` (l.123) for `src`.
- `inFileThreads.ts`: `readTarget` (l.130, expects exactly four code attributes) dispatches on
  `kind`; `DocumentThread.target` and `planCreate` take the union. `readThreadBlock` already
  allows one `<target>` before the first comment.
- New `shownPictures.ts` (beside `shownCode.ts`), the one host enumeration of counted pictures:
  the rank between markers, the `src`, and for create the source offsets of picture N of a
  top-level block.
- `inFileSource.ts`: `findTargets` resolves an image target (not found, never outside the
  markers); `findRetargetable` must leave image threads out.
- `inFilePlacement.ts`: `planNewThread` already takes `SourceRange` offsets, so give it the
  picture's offsets; it places inline markers or widens.

### Protocol and session

- `pageToHost.ts` l.376 (validate the union), `pageToHostMessages.ts` (~l.397),
  `hostToPage.ts` l.275 (`PostedCommentThread.target`).
- `documentComments.ts`: posting, `placedTargetBlock` (code only) gets an image twin that gives the
  rank between the written markers, `planCodeRetarget` guard.
- `session/features/comments.ts` `handleCreate` l.620: branch on kind. The file is 708 of 800
  lines: put the image logic in `documentComments.ts`.

### Page (`src/page/modules/`)

- New `imagePictures.ts`: which DOM pictures count, their rank in the top-level block, native size,
  drawn box (content box, viewBox fit).
- New `imageFrames.ts` (drag, conversion, frames in progress and their remove control) and
  `imageOverlay.ts` (saved frames, repositioning).
- `commentThreadData.ts` `codeTargetOf` drops every non-code target today.
- `commentPlan.ts`: `place` dispatches on kind; the walk collects only `IMG` and `SKIP` holds
  `svg`, so `figure.myst-svg-figure > svg` must be collected there.
- `commentPlacements.ts` (`updateImages`, `marks`, `holders`), `commentThreads.ts` (frames as
  holders, popover "Target not found" line, today code-worded at l.384, `pressOutside`),
  `commentCompose.ts` (`showBox` union, no Save with no frame, both `dismiss` handlers l.539-555).
  The last two are at 632 and 631 lines: keep new logic out of them.
- `reviewCommentStyles.ts` (overlay, dotted when resolved, hidden with comments off, compose
  frames), `runtime.ts` (~l.194-212 wiring).

### Outside `src/`

`skills/review/scripts/comment.py` (`parse_target` returns None unless `kind="code"`; `describe`,
`do_list`; `parse_messages` already skips an image target) and its `SKILL.md`; the writing skill
(`SKILL.md` Review row names code only, `references/examples.md`); `docs/user/review-comments.md`;
glossary; `CHANGELOG.md`; requirements as the spec lists them.

## Risks

1. **The page does not have the source `src`.** The sanitizer rewrites it to a webview URI, so
   "send `src`, the host compares" cannot be a string compare. Smallest way within the spec (no
   render change): the page sends the DOM `src`; the host maps it back through
   `preview.webview.resources` (URI to path, already used by `htmlExport.ts` l.90) and compares
   with the source address resolved from the document's folder; remote addresses compare as text.
   `handleCreate` already refuses a stale `revision` for a block selection, a second guard.
2. **"As written in the source" is not the parsed url.** markdown-it normalises it:
   `<images/my pic é.png>` gives `images/my%20pic%20%C3%A9.png` (run on markdown-it; `a%20b.png`
   stays, `x&amp;y.png` gives `x&y.png`). Create, find and the docs must share one extractor and
   state which form it stores.
3. **Two counts of the same rank** (source on the host, DOM on the page) can differ:
   - a raw `<picture>` with colour-scheme sources is one source `<img>` but two or three DOM `img`
     (`themePicture`, `mystRawHtml.ts` l.180): count the `picture` once and frame the shown one;
   - footnote pictures move to the end of the page, out of their source block;
   - included content, diagram figures (Mermaid and PlantUML draw `img` too), the properties card
     and icon `svg` must be left out on the page exactly as on the host;
   - a one-line raw `<svg>` is a paragraph of inline HTML without `prepareRawSvg`
     (`topLevelBlocks` and `walk` must use `expandAsShown` / `prepareRawSvg`).
   A test per picture form comparing both counts is the cheap guard.
4. **Source offsets of a picture are new work.** Parser positions are by line; offsets need a scan
   of the block (`imageOrAutolinkEnd`, `imgAlone`). With `kind: "offsets"`, `planNewThread` does
   not check that inline markers survive on the page (`shown` stays empty): a marker in a raw HTML
   block can be dropped. Make image create run that check.
5. **Retarget leaks to image threads.** Block markers around a figure or svg give
   `retarget: "content"`; it is posted because `target` exists, and `planCodeRetarget` would let a
   code target overwrite the image one. Exclude image targets in both places.
6. **Gestures collide with existing listeners.** A second frame is a "press outside" for
   `commentCompose` and `commentThreads`; the `click` after a drag must be swallowed (link, thread
   popover, edit-mode editor of `pageInput.ts` and `bindEditModeCaptureClicks`) while a click with
   no movement is left alone; `preventDefault` on `pointerdown` also suppresses mouse events;
   `dragstart` of images must be stopped (the preview has file drop). Install order decides.
7. **Overlay inside the content** would change export, copy, morph, `:last-child` and the width
   verdicts (`widthVerdicts.ts` `IMAGE_MARK`, REVIEW-223). Prefer a layer outside the content,
   placed from measured boxes and redrawn on resize, zoom, width mode, image load, content patch
   (`contentPatch.ts` l.143 `commentThreads.apply()`) and inner scrollers (wide tables, which also
   need clipping). A frame over a linked picture then takes the press (spec: opens the popover).
8. **Inline SVG has no whole-picture outline today** (a thread around it shows a badge): the
   not-found and "all frames outside" outlines are new for it.
9. **Values measured from what changes:** the pinned length and SHA-256 of `COMMENT_CSS` in
   `test/core/preview/commentStyles.test.ts` (and `.secrets.baseline`, as CR-589's last commit);
   `attributes.size === 4` in `readTarget`.
10. **Test files near the 1500 limit:** `scenarioDefinitions1.ts` 1472, `scenarioDefinitions2.ts`
    1413, `capture_comment_checks.py` 1291: add new files. `45-review-threads.md` feeds many
    scenarios: append the image threads at its end.

## Questions for the user

None.

## Evidence plan

Kind: new UI behaviour in the preview, a file format addition and a review-skill output. Rule:
"Screenshots in the PR" of `pull-request.guidelines.md` (Verifier; before on a detached worktree of
the base, after at the pushed head; targeted scenarios or CI visual artifacts; light and dark;
`work/verifier/evidence/`). No image shows the username or home folder.

| Shows | Before (CR-589 head) | After |
| --- | --- | --- |
| Saved threads (fixture 45 with image threads, zoom 70 % and 200 %, light and dark) | image thread blocks "not valid": listed orphaned, no frames | frames, dotted resolved frame, inline SVG frame, not-found outline with its popover line |
| Drawing | a drag does nothing but the browser's image drag | scenario with two drawn frames, remove controls, Comment box open |
| The file written | no way to point at a part of a picture | the Markdown diff from a real create (integration test): markers, `<target>`, image line unchanged |
| `comment.py list` and `--json` on the same file | no target line | `src`, rank, frames |

Logs rather than pictures: the real Chromium check (same native frame at 70 % and 200 %, each width
mode; measured native sizes of the SVG cases), the heavy CI run
(`gh workflow run ci.yml --ref <branch> -f heavy=true`) and `just preflight`.

Not shown by a still: the live drag, the suppressed native image drag, a click still following a
link (tests only).
