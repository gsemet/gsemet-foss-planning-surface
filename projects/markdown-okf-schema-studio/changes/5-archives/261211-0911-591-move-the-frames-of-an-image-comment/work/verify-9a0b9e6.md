# CR-591 verification

Head: 9a0b9e60a067a37dc35cb083f751a6dad1de4739

Result: NOT VERIFIED. The code claims of the specification hold. Three claims fail: one in the user
guide, two in the PR description (see "Failed" at the end).

Paths: `<H>` is the CR worktree, `<W>` is this CR folder's `work/`. Probe scripts are in
`<W>/scratch/verifier/`; they take the worktree as an argument.

Every claim below is judged at `9a0b9e6` unless it names another SHA.

## C1. Head, tree, base (9a0b9e6)

Command: `git rev-parse HEAD; git status --porcelain; git log --oneline b2fce848..HEAD; gh pr view 677 --json headRefOid`

```
9a0b9e60a067a37dc35cb083f751a6dad1de4739
(status: empty)
9a0b9e60 fix(render): drop a refused frame change's reason once its popover closes
e47ed719 feat(render): move, resize and remove the frames of an image comment
{"headRefOid":"b2fce848c6c2ceff10bec2ceb550689b0e557ca2", ...}
```

No file under `src/core/render/` changes (`git diff --stat b2fce848..HEAD`).

## C2. Focused tests pass at the head, fail on the base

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

Command: C2 at the head. `CR 591: previewCommentRetarget validates a picture target` passes (fails
at b2fce84).

## C5. Evidence "Page" (9a0b9e6)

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

## C8. Evidence "Real VS Code" (9a0b9e6)

CI only. Command: `gh run view 48715246754 --json headSha,event,conclusion,jobs`:
`9a0b9e60a067a37dc35cb083f751a6dad1de4739 workflow_dispatch success`, jobs `integration (1)`, `(2)`,
`(3)`, `acceptance`, `stress (1)`, `(2)`, `perf` all success. Job log:

```
integration (2) ... 2026-12-11T04:46:42Z passed: real-input/comment-frames-change (2989 ms)
```

The scenario that ran (`test/integration/realInput/imageFrames.ts`, `scenarioCommentFramesChange`)
drags one of two frames, removes the other (no remove control left), checks the image line, one undo
restores the removed frame, changes the image address, draws a frame, and the mention goes.

## C9. Evidence "Visual", before and after (b2fce84, 9a0b9e6)

Job `visual-4` of run 48715246754: `passed: review-annotations/v48-image-frames-popover-light-900`.

Own pairs, same page action on both (see `<W>/verifier/evidence/before-after.md`):

- `<W>/verifier/evidence/before-popover-light-b2fce84.png` / `after-popover-light-9a0b9e6.png`
- `<W>/verifier/evidence/before-popover-dark-b2fce84.png` / `after-popover-dark-9a0b9e6.png`

Capture facts: before, grips 0, remove controls 0, the popover covers the picture; after, 16 grips,
2 remove controls, popover below the picture, covering none of it. The four images were opened: no
user name, no home path.

## C10. Evidence "Performance" (9a0b9e6)

Run 48715246754: `perf KPI: all 2 KPIs within their maximums` (SwRS-231); the SwRS-223 and -224
tests run in job `static` (success).

## C11. Evidence requirements and gates (9a0b9e6)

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

The failing line (`docs/user/review-comments.md:366`): "Each change is written to the file at once,
as one step of the editor's undo". The Studio does not save the file: the change goes to the open
document, which stays unsaved. The same guide says so at lines 46-47: "Each action edits the open
document, as one undo step. The Studio does not save the file: save it yourself, or let autosave do
it."

Command, from `<H>`:
`node --import ./scripts/register-myst-patches.mjs <W>/scratch/verifier/probe_save.js <H>`

```
results [[true,null]]; edit lists 1; save calls 0; document dirty true
```

Code: `src/session/features/documentComments.ts:154` calls `applyWrittenEdits`
(`src/session/sessionDocuments.ts:101`), which calls `documents.applyEdits` only.

Suggested text: "Each change edits the open document at once, as one step of the editor's undo ..."

The CHANGELOG line (with `PR #678`) and the glossary "Grip" entry match the diff.

## C13. A delivered change the PR description does not mention (b2fce84, 9a0b9e6)

`nativeFrame` (`src/page/modules/imagePictures.ts`) now keeps a drawn frame inside the native size
floored to two decimals. This changes the creation of an image comment (CR-590), not only the edit.

Command: `probe_node.js <root> edge`, run in both trees; a new frame drawn past the corner of an
inline SVG with `viewBox` 595.276 x 420.944:

```
b2fce84: {119.05, 119.06, 476.23, 301.88}  right 595.28 > 595.276  accepted by isPageToHostMessage: false
9a0b9e6: {119.05, 119.06, 476.22, 301.88}  right 595.27            accepted by isPageToHostMessage: true
```

So at b2fce84 such a comment could not be saved, and at the head it can. The PR description says
nothing about it.

## C14. CI at the head (9a0b9e6)

Command: `gh pr checks 678`: `checks`, `report`, `security`, `static`, `static-windows`,
`viewer-graph`, `visual`, `visual-2`, `visual-3`, `visual-4`, `visual-scope` pass; the heavy jobs
skip there and passed in run 48715246754 (C8).

## PR description

Command: `gh pr view 678 --json headRefOid,title,body,isDraft`: head 9a0b9e6, draft, body equal to
`<W>/pr-body.md`.

Checked and consistent with the diff: Summary (but see Wording), Deliverables, Changes, Blast
radius (files stay readable, C7), Autonomous decisions (C5, C6 and the page tests, drag on another
picture included), Known gaps (C5 K and G2, C12), Local gates box (C11), Review box
(`r3 inspector approved at e47ed719`, `committed as 9a0b9e60`), Internal references.

## Failed

- Failed: user guide: "Each change is written to the file at once" is false, the Studio does not save
  the file (C12); fix `docs/user/review-comments.md:366`.
- Failed: PR evidence: Impacts has no before/after screenshots and no "No visual change" line while
  the change is visible (`pull-request.guidelines.md`); attach the two pairs of C9 to Impacts,
  captioned `b2fce84` and `9a0b9e6`.
- Failed: PR against diff: the edge fix to drawing a new frame (C13) is not mentioned; add to
  Changes: "A new frame drawn to the edge of a picture whose size has more than two decimals can now
  be saved (it was refused)."

## Wording

- Wording: Summary: "only the commit on top of that branch is new here" -> "only the commits on top of that branch are new here"
- Wording: Impacts: "so
that it does not cover the frames" -> "so
that, when there is room, it does not cover the frames"
- Wording: Test plan: "New or changed tests (they fail on the previous code)" -> "New or changed tests (they fail on the previous code, except one session guard that already passed; the real VS Code scenario ran at the head only)"
- Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: PR checks and dispatch run 48715246754 at `9a0b9e6`"

NOT VERIFIED
