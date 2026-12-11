# CR-591 verification

Head: 721251e30e10ec010a33aae5f9fbeb6d849be043

Result: VERIFIED. The previous judgment (`verify-9a0b9e6.md`, NOT VERIFIED at 9a0b9e6) failed one
user guide sentence and two PR description claims; all three hold now. Two wording lines, below.

Paths: `<H>` is the CR worktree, `<W>` is this CR folder's `work/`. Probe scripts are in
`<W>/scratch/verifier/`. Claims D1 to D7 are judged at `721251e`. Claims C2 to C13 are carried from
the previous judgment; each says its SHA and why.

## D1. Head, base, and what the move changed (721251e)

`git rev-parse HEAD; git status --porcelain; git ls-remote origin refs/heads/main <branch>`:

```
721251e30e10ec010a33aae5f9fbeb6d849be043   (HEAD and the remote branch; status empty)
c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa   refs/heads/main (also the merge base; no merge commit)
```

`git rev-parse b2fce848^{tree} c0d08b2f^{tree}`: both `b0a94a5afc8f600cafb6a3e70156a721bb43e62c`.

`git range-diff b2fce848..9a0b9e60 c0d08b2f..721251e3`:

```
1:  e47ed719 = 1:  8daef528 feat(render): move, resize and remove the frames of an image comment
2:  9a0b9e60 = 2:  e9a9db92 fix(render): drop a refused frame change's reason once its popover closes
-:  -------- > 3:  721251e3 docs(render): say a frame change edits the open document
```

`git patch-id --stable`: e47ed719 and 8daef528 both `803979a09cf8...`; 9a0b9e60 and e9a9db92 both
`52ddfee6423f...`.

`git diff --stat 9a0b9e60 721251e3`: `docs/user/review-comments.md | 2 +-`, 1 file. So code, tests,
requirements, CHANGELOG and glossary are the ones judged at 9a0b9e6, on the same base tree.

## D2. User guide: the new sentence (721251e)

`docs/user/review-comments.md:366`: "Each change edits the open document at once, as one step of the
editor's undo, and only the `<target>` element changes." It agrees with lines 46-47 of the same
guide. It holds:

`node --import ./scripts/register-myst-patches.mjs <W>/scratch/verifier/probe_save.js <H>`:

```
results [[true,null]]; edit lists 1; save calls 0; document dirty true
```

`node --import ./scripts/register-myst-patches.mjs --test out/test/session/imageRetarget.test.js
out/test/core/comments/imageRetargetPlan.test.js` (`out/` built after the head commit):

```
✔ only the target element changes, and an untouched frame keeps its text, whatever the line endings
✔ changed frames are written into the target element alone, in one undo step, whatever the render
✔ a thread on a whole picture takes a target, and the picture's line stays
✔ a change of frames that cannot be written is refused and changes nothing
tests 13, pass 13, fail 0, skipped 0
```

Code: `comments.ts` `handleRetarget` -> `planImageRetarget` -> `editDocument` ->
`applyWrittenEdits` -> `documents.applyEdits(..., { ownUndoStep: true })`; in
`src/host-vscode/documents.ts` that is `editor.edit` (undo stops both sides) or
`workspace.applyEdit`; neither saves. `save` is a separate method, not on this path.

The other rows of the guide table are carried (C12 below).

## D3. Local gates and CI at the head (721251e)

Local, cited not rerun: `<W>/gates/preflight-721251e.log` (not a `chantier gate` log; first line
`rm -rf out .artifacts`; none in `chantier.yaml`); `chantier handoff CR-591` shows
`before first push at 721251e: just preflight: pass` and
`before first push at 721251e: just requirements-ids-check origin/main: pass`.

```
line 8:   check-requirement-ids: passed (4 ids added, 43 refs compared)
line 41:  check: passed
line 320: security-scan: passed for commit 721251e30e10ec010a33aae5f9fbeb6d849be043 (blocking findings 0, failures 0)
line 321: ci-security: passed
line 322: preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; CI runs them (...)
```

`gh pr checks 678`: `checks`, `report`, `security`, `static`, `static-windows`, `viewer-graph`,
`visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope` pass; the heavy jobs skip there.

`gh run view 48730441056`: `721251e30e10ec010a33aae5f9fbeb6d849be043 workflow_dispatch success`;
`integration (1)`, `(2)`, `(3)`, `acceptance (trust-security)`, `stress (1)`, `(2)`, `perf`,
`static`, `static-windows`, `security`, the four visual jobs, `report`, `gallery`, `checks` success.

## D4. Real VS Code, visual and performance at the head (721251e)

`gh run view 48730441056 --log` (`<W>/scratch/artifacts-48730441056/run.log`):

```
integration (2) 2026-12-11T06:46:02Z passed: real-input/comment-frames (2352 ms)
integration (2) 2026-12-11T06:46:05Z passed: real-input/comment-frames-change (2734 ms)
visual-4        2026-12-11T06:47:28Z passed: review-annotations/v48-image-frames-popover-light-900
perf            2026-12-11T06:47:56Z perf KPI: all 2 KPIs within their maximums
```

What the change scenario drives is described under C8 of the previous judgment (same test code, D1):
drag one of two frames, remove the other, check the image line, one undo restores it, change the
image address, draw a frame.

## D5. PR description, as posted (721251e)

`gh pr view 678 --json headRefOid,baseRefName,isDraft,title,body,mergeStateStatus`: head `721251e`,
base `main`, draft, `CLEAN`. The posted body equals `<W>/pr-body.md` (`diff`: only a trailing blank
line). `gh pr view 677`: `MERGED`, merge commit `c0d08b2f`, so "It builds on the frames added by
#677, now merged" holds.

| Posted claim | Proof |
| --- | --- |
| Summary, Deliverables, Changes against the diff | D1 (the new commit is the guide sentence, under "User guide ... updated"), C3, C5, C7 |
| "A new frame drawn to the edge of a picture ... can now be saved" (was missing) | C13 |
| Impacts has before and after pictures (were missing) | D6 |
| Popover placement; files of the previous version read as before | C5 probe L, C7 |
| Blast radius, Autonomous decisions, Known gaps | C5, C6, C7, C12 |
| Tests fail on the previous code, one guard excepted (checked) | C2 |
| Requirements and Changelog boxes (checked) | C11, D1 |
| Local gates at `721251e` (checked) | D3 |
| Review: approved, committed as `721251e` (checked) | `chantier log CR-591`: `r4 inspector approved at e9a9db92c09335b2266225a000753fa44901528c`, `r4 approved at e9a9db92, committed as 721251e30e10ec010a33aae5f9fbeb6d849be043` |
| "Verified: not yet" (unchecked) | this judgment |
| CI green at `721251e`, full run 48730441056 (checked) | D3 |
| Internal references; no `issue:` line in the specification | spec folder searched for `^issue`: none |

Rendering: the sections, the mermaid block and the table have their line breaks; the four image URLs
answer HTTP 200 `image/png` (D6). No `STALE` mark.

## D6. Pictures in the PR (b2fce84 and 9a0b9e6, carried to 721251e)

`git ls-remote origin`: `2cabda4a4832...` is
`refs/heads/chantier/batch-14/cr-591-move-resize-and-remove-the-frames-of-an--assets` (the screenshot
branch of the pull-request guideline). Each posted URL was downloaded to
`<W>/scratch/verifier/pr-images-721251e/`; `git hash-object` of the download equals that of the file
in `<W>/verifier/evidence/`:

```
before-popover-light-b2fce84 200 image/png  38085081fba7  same
after-popover-light-9a0b9e6  200 image/png  03c15307a9a8  same
before-popover-dark-b2fce84  200 image/png  a2b3c7742dd8  same
after-popover-dark-9a0b9e6   200 image/png  471fbba7fe8b  same
```

Carried: the "before" shots were taken at b2fce84, whose tree is c0d08b2f's; the "after" shots at
9a0b9e6, and only a user guide sentence changed since (D1). Look at this head: the four images
opened; made-up fixture names only, no user name, no home folder. They show what their captions say
(before: no grip, popover over the picture; after: 16 grips, 2 remove controls, popover below).

## D7. Wording (721251e)

- Wording: Impacts: "Before (`c0d08b2`)" -> "Before (`c0d08b2`, carried from `b2fce84`: same tree)"
- Wording: Impacts: "carried from `9a0b9e6`)" -> "carried from `9a0b9e6`: only a user guide sentence changed)"

---

# Carried claims

Carried from the judgment of 2026-12-11 at 9a0b9e6 (`verify-9a0b9e6.md`). The only change since is
one sentence of the user guide (D1), which none of these proofs exercises. C8, C9, C10 and C14 of that
judgment were judged again at 721251e (D3, D4, D6).

## C2. Focused tests pass at the head, fail on the base

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

Command at the head (after `npm run compile && npm run bundle`):

```
STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec \
  out/test/page/modules/imageRetarget.test.js out/test/session/imageRetarget.test.js \
  out/test/core/comments/imageRetargetPlan.test.js out/test/core/protocol/pageToHost.test.js \
  out/test/core/preview/commentStyles.test.js out/test/page/imageFramesShownInChromium.test.js
```

Output at 9a0b9e6: `tests 77, pass 77, fail 0, skipped 0`.

Same command at b2fce84 (detached worktree, the head's changed test files copied in): `tsc` reports
10 errors, all for names or modules the base lacks; then `tests 64, pass 48, fail 16`: the 6 plan
tests, the pinned stylesheet text, `CR 591: previewCommentRetarget validates a picture target`, one
test of `imageFramesShownInChromium`, 6 session tests, and the whole page file
`imageRetarget.test.js` (module missing). One new session test, `a thread block that is not valid is
never rewritten`, already passes on the base. The real VS Code scenario was not run on the base.

## C3. Evidence "Edit plan" (9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

Command: C2 at the head. Passing tests:

```
only the target element changes, and an untouched frame keeps its text, whatever the line endings
a removed frame goes, an added one comes last, and a frame outside the picture is written as it stood
a target replaced on another picture takes its rank and address
an inline SVG picture keeps picture="svg"
a thread block with no target takes one before its first message, the picture's line unchanged
markers wrap one picture and nothing else, or the thread takes no frame without a target
a thread block that is not valid is never rewritten
```

## C4. Evidence "Message" (9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

Command: C2 at the head. `CR 591: previewCommentRetarget validates a picture target` passes (fails
at b2fce84).

## C5. Evidence "Page" (9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

Command: C2 at the head. Passing tests:

```
the open thread's frames move and resize, and the whole target is sent on release
a dragged frame stays inside its picture and a side keeps the shortest length
a small frame can be moved and removed, a linked picture is not followed, the last frame stays
a drag on the open thread's picture adds a frame and keeps the popover and the draft
a click without a movement on a picture that takes frames does nothing
a thread on a whole picture takes frames when its markers wrap that picture alone
a target not found is replaced from any picture between its markers; elsewhere is outside
another picture of a found target's markers, an included one and a diagram file are outside
no grip with comments hidden or in an open block editor; edit mode has them
a preview that does not offer Reply has no grip and no remove control
saved frames: overlap, keyboard, resolved, cut, outline and not found
a drag on a saved frame draws a new one, not on another picture, with comments hidden or for the open thread
the popover beside a picture low in the window stays inside the window
```

Own probes on the built page (Playwright Chromium):
`uv run --no-sync --group docs python <W>/scratch/verifier/probe_page.py <H>`, thread with frames
`[30,12,90,30]` and `[150,66,100,36]` on a 300x120 picture:

```
== A. each grip of frame 0, drag +10,+5 native
  nw [40,17,80,25]  n [30,17,90,25]  ne [30,17,100,25]  e [30,12,100,30]
  se [30,12,100,35] s [30,12,90,35]  sw [40,12,80,35]   w [40,12,80,30]   popover open: True (each)
== B. move: [[40,17,90,30],[150,66,100,36]] rank 1 popover open: True
== B2. while waiting a second drag sends nothing: messages 1
== G. refusal: frame x,y before answer 172.8 143.2, after refusal 147.6 130.7 (stored); popover has reason: True
      popover after Escape: False, grips 0; reopened same thread, reason shown: False
== G2. another thread opened without closing, then back: reason shown again: True (declared known gap)
== H. no answer from the host: frame back at the stored place, alert shown
== C/D/E. click on the picture outside frames: sent 0, popover open
          Escape during drag: followed 40 20, back 0 0, sent 0, popover open
          release where started: sent 0
== J. drag outside the frames: [[30,12,90,30],[150,66,100,36],[130.96,59.53,20,10]]; 3 frames, 3 remove controls
== F. remove down to one: sent [[30,12,90,30]]; 1 frame, 8 grips, 0 remove controls
== I. resolved thread: popover with Reopen, 8 grips, 0 remove controls; move sent [[21.91,15.95,40,20]]
== K. touch drag (CDP touch events) on a frame: sent 0
== L. popover placement, overlap with the picture 0 px2 and inside the window in all four:
      1800x1000 beside; 900x1000 below; 560x1000 below; 900x560 below, shorter (h=135)
```

`probe_outside.py`: with a popover open, a drag on another thread's inline SVG, on another thread's
depot picture and on an H2 heading: sent 0, popover closed, grips 0.

The 20-frame limit and the draft kept are asserted by the page tests above.

## C6. Evidence "Real Chromium page": zoom and width (9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

The specification names `test/visual/capture_comment_checks.py`; it is delivered as the page test
`the same move sends the same native frame at every zoom and width`
(`test/page/modules/imageRetarget.test.ts:743`), declared in the PR's autonomous decisions. It
passes (C2). What it covers: preview zoom 70 % and 200 %; a PNG without `width`, an SVG file with
`:width: 300px` (the test asserts the width applies) and an inline SVG picture without `width`.
So 70 %, 200 %, PNG, SVG file and inline SVG are covered; the `width` option is covered on the SVG
file only. The cell "PNG with a width" was closed by a probe:

`node --import ./scripts/register-myst-patches.mjs <W>/scratch/verifier/probe_node.js <H> edge linked widthpng`

```
widthpng: width option applied: true
widthpng at 70 %: picture drawn 300.0x168.8 px; sent {"x":480,"y":270,"width":480,"height":270} (expected 480,270,480,270)
widthpng at 200 %: picture drawn 300.0x168.8 px; sent {"x":480,"y":270,"width":480,"height":270} (expected 480,270,480,270)
```

Same probe, a linked picture:

```
linked, highlight of a whole-picture thread: posted []; popover open
linked, frame of the open thread: posted []; popover open
linked, outline of a not-found thread: posted []; popover open
```

## C7. Evidence "Host" (9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

Command: C2 at the head. Passing tests:

```
changed frames are written into the target element alone, in one undo step, whatever the render
a frame left outside a smaller picture is written as it stood
a thread on a whole picture takes a target, and the picture's line stays
the page is told which threads without a target wrap one picture alone
a target that is not found is replaced on a picture between the markers, and is then found
a change of frames that cannot be written is refused and changes nothing
```

The undo step is asserted by these tests for move, remove and add. For the two other writes:
`node --import ./scripts/register-myst-patches.mjs <W>/scratch/verifier/probe_session.js <H> <base>`
printed for the first frame on a whole-picture thread and for a not-found replacement:
`results [[true,null]]; applied edit lists 1; options [{"ownUndoStep":true}]`. The same probe: the
b2fce84 parser reads the head-written file (target and frames read, no reason).

## C11. Evidence requirements and gates (9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

`just requirements-lint` (run here): `main paths: 101 StRS checked, 679 SwRS citations, all valid`,
`use case diagrams: 99 StRS checked, all parse`, exit 0.
`just requirements-update` (run here): `0 indexes updated`, `0 requirement OKF projections updated`,
exit 0, `git status --porcelain` empty. The W2 cross-link warnings do not fail it.

Preflight, cited not rerun: `<W>/gates/preflight-9a0b9e60.log` (not a `chantier gate` log; first line
`rm -rf out .artifacts`, no SHA; `chantier handoff CR-591` shows the note
`before first push at 9a0b9e6: just preflight and requirements-ids-check: pass`, and no long gate in
`chantier.yaml`):

```
line 8:   check-requirement-ids: passed (11 ids added, 40 refs compared)
line 41:  check: passed
line 320: security-scan: passed for commit 9a0b9e60a067a37dc35cb083f751a6dad1de4739 (blocking findings 0, failures 0)
line 321: ci-security: passed
line 322: preflight: visual, viewer-graph, integration, acceptance, perf, report and gallery stages skipped on Windows; ...
```

Lines 323-326 of that file are a leftover tail of a longer, earlier failed run (`failures 5`,
`ci-security: FAILED`). The pass above and the CI job `security` at the same head (success) are the
proof.

## C12. User guide claims, "Change the frames of a saved comment" (9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

| Claim | Verdict | Proof |
| --- | --- | --- |
| Open thread, resolved or not | holds | C5 probe I, test `saved frames: ... resolved` |
| Eight grips and a remove control per frame; preview and edit mode | holds | C5 tests, C9 |
| Mouse or pen, no keyboard way | holds | C5 probe K, keyboard test; pen by code only (`imageRetarget.ts` ignores only `pointerType === "touch"`) |
| Drag inside moves, corner or edge resizes, stays inside, stops at 8 px | holds | C5 probes A and B, test `a dragged frame stays inside its picture` |
| Remove; the last frame has none | holds | C5 probe F |
| Drag outside frames adds, up to 20 | holds | C5 probe J, page test |
| A click without a drag does nothing | holds | C5 probe C, page test |
| Linked picture still followed except highlight or outline | holds as written; frames are not named (declared known gap) | C6 linked probe |
| **Each change is written to the file at once** | **FAILS** | below |
| One undo step, only `<target>` | holds | C3, C7, C8 |
| Escape drops; a refusal puts frames back and says why | holds | C5 probes D and G |
| Whole-picture comment takes frames; not-found takes a new one | holds | C3, C5, C7 |

The row marked FAILS was judged again at 721251e and holds (D2).

## C13. The edge fix to drawing a new frame, now named in the PR description (b2fce84, 9a0b9e6)

Judged at 9a0b9e6; carried from 9a0b9e6: only docs/user/review-comments.md:366 changed since, on the same base tree (D1).

`nativeFrame` (`src/page/modules/imagePictures.ts`) now keeps a drawn frame inside the native size
floored to two decimals. This changes the creation of an image comment (CR-590), not only the edit.

Command: `probe_node.js <root> edge`, run in both trees; a new frame drawn past the corner of an
inline SVG with `viewBox` 595.276 x 420.944:

```
b2fce84: {119.05, 119.06, 476.23, 301.88}  right 595.28 > 595.276  accepted by isPageToHostMessage: false
9a0b9e6: {119.05, 119.06, 476.22, 301.88}  right 595.27            accepted by isPageToHostMessage: true
```

So at b2fce84 such a comment could not be saved, and at the head it can.



VERIFIED
