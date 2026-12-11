# Move, resize and remove the frames of an image comment

Short name: `image-comments` (move part). Repository: `markdown-okf-schema-studio`. Destination:
batch-14 (answer 7). Second of the two image change requests of image-comments-Q8: the first,
`comments-on-frames-of-an-image` (CR-590), creates and shows frames and "Target not found"; this
one moves, resizes and removes a frame of a saved thread, and draws frames on an existing thread.

Stack in batch-14 (image-comments-Q8, CR-590's F10): `move-a-code-comment-target` (CR-589), then
`comments-on-frames-of-an-image` (CR-590), then **this change**, then `move-a-text-comment-edges`.
Base: the branch of CR-590. This change needs the image `<target>` format, the finding again, the
frame overlay and "Target not found" that CR-590 delivers, and CR-589's `previewCommentRetarget`
message and its host write; it changes none of their rules except where it says so.

In this specification, "answer N" is entry N of the list "Answers" of `02-answers.md`,
"image-comments-QN" an entry of its "Questions of the specification", "Fn" an entry of its "Spec
critic" section, and "decision N" an entry of the list "Decisions" below.

## Goal

After CR-590 a reviewer draws frames on a picture when creating a comment, but the frames are then
fixed for life: a frame drawn a little off, one too many, or a frame on a picture replaced under a
new address can only be fixed by deleting the thread and losing its discussion. A thread that was
created on the whole picture can never be narrowed to a part of it.

After this change, while a thread's popover is open, the reviewer:

- **moves** a frame by dragging it, and **resizes** it by dragging one of its eight grips;
- **removes** a frame with its remove control, except the last one;
- **draws** new frames on the picture: on a thread that already has frames (up to 20), on a
  whole-image thread whose markers wrap that one picture, or on a thread whose target is not found
  (answer 6: "the user can move or resize the target afterwards").

Every change writes only the thread's `<target>` element, as one undo step; the picture, its
Markdown and the thread's markers are never altered (answer 3, image-comments-Q4). Pointer only:
there is no keyboard way, as for code (CR-589's decision 23, request).

## Decisions

1. Answer 1: the commented content is not altered; the thread sits on the whole block and
   metadata points more precisely. Here: a change writes only the `<target>`.
2. Answer 2, diagram: not in this change; a diagram's target is moved by the diagram change
   request.
3. Answer 3, image: the metadata points at one or several frames precisely; this change edits those
   frames.
4. Answer 4: three change requests, code, then image, then diagram; this is part of the image one.
5. Answer 5: the code granularity; for a picture the granularity stays CR-590's frame, a rectangle
   in the picture's native coordinates with at most two decimals.
6. Answer 6: the second half, "the user can move or resize the target afterwards", is this change:
   a found target's frames are moved, resized, removed or added; a not-found target is replaced by
   frames drawn on a picture between the thread's markers (see "Drawing frames on an existing
   thread").
7. Answer 7: batch-14.
8. Owner, 2026-12-10: precise targets cover images, and SVG inline or external, and code. Every
   picture CR-590 lets take frames can have its frames moved here: an image file with a native
   size, an SVG file shown as an image, and an inline SVG picture (decision 21).
9. image-comments-Q1: frames live in the picture's native coordinates; a move, a resize and a new
   frame are converted from what the pointer sees with CR-590's conversion (drawn box, zoom, width
   mode, margins, `width` or `scale` option, device pixel ratio measured, never assumed).
10. image-comments-Q4: overlay only, the picture is never changed. A frame is moved over the picture,
    never into it.
11. image-comments-Q8: two change requests, create then move, stacked in batch-14; this one is the
    move part.
12. image-comments-Q11 and the Chief of Staff's settled points: `StRS-MDOKFSTUDIO-REVIEW-003`, as
    approved there and as CR-589 leaves it ("or moves its target"), is not changed here.
13. Settled by the Chief of Staff (Q2 of CR-590): several frames per thread; here the reviewer can
    add frames to a saved thread, up to the limit. A plain click on an image inside a link still
    follows the link.
14. Settled by the Chief of Staff (Q5 of CR-590), as CR-590 applies it with image-comments-Q12: the
    pictures that can take frames are CR-590's; a broken image and a picture with no native size
    take none, so their frames cannot be moved or drawn while they are so.
15. Settled by the Chief of Staff (Q6 of CR-590): at most 20 frames per thread; a frame at least
    8 by 8 CSS pixels as drawn; values with at most two decimals. A new frame past the 20th is not
    offered; the resize stop is decision 26.
16. Settled by the Chief of Staff (Q10 of CR-590): same review-skill scope as CR-588. `comment.py`
    reads the `<target>` CR-590 defines; a change here writes the same format, so the skill is not
    changed.
17. Settled by the Chief of Staff (Q9 of CR-590): stacked on CR-590, itself on CR-589 (header).
18. Scope of this change request: moving, resizing, removing frames, and drawing frames on an
    existing thread (Q3, Q7 of CR-590's answers). Creating and showing frames and "Target not
    found" stay CR-590's.
19. Request: no keyboard way, as for code (CR-589's code-comments-Q14).
20. Request: the frames are changed while the thread popover is open, as CR-589's grips show only
    while the popover is open (code-comments-Q13).
21. image-comments-Q12 (from CR-590): inline SVG is in. An `svg` fence and a raw `<svg>` block take
    frames, in the picture's own units (from the top-left of the `viewBox`); its target carries
    `picture="svg"` in place of `src` and is found by rank, as CR-590's answers settle it.
22. Settled by the Chief of Staff: eight grips per frame (four corners, four edge middles), dragging
    the frame moves it, a remove control per frame; the last frame has no remove control (removing a
    target is out of scope, as for code); adding frames to a framed thread (up to 20) and replacing
    a not-found target are in.
23. F2: only a thread with no target whose markers wrap that one picture and nothing else (the
    picture alone in its paragraph, a `{figure}`, an `{image}`, an `svg` block) can get frames; the
    page does not offer it for another whole-image thread, and the host refuses it, as CR-589 does
    for code.
24. F3: on a picture the open thread can take frames on, a press never closes the popover and a
    drag adds a frame; anywhere else, a press is a press outside as today and that gesture draws
    nothing.
25. F4: untouched frames are written exactly as stored; the host checks only a changed or new frame
    against the sent native size; a frame not drawn (wholly outside a smaller picture, CR-590's F1)
    still counts.
26. F5: a frame shown smaller than 8 by 8 CSS pixels can be moved and removed; a resize can only
    grow it, until 8 by 8.

What CR-543 (`comment-threads-in-file`), CR-588, CR-589 and CR-590 settled still holds unless this
specification says otherwise: the `COMMENT` format and the image `<target>`, the states and orphan
reasons, the writes through the editor buffer as one undo step, the refusals and their texts,
`preview.showComments`, a thread block that is not valid never rewritten (`FIX_THREAD_BLOCK` of
`src/core/comments/inFileThreads.ts`), a target never looked for outside its thread's markers, and
a thread never re-attached to another block by a guess.

## What the reviewer sees and does

### When the frames can be changed (`src/page/modules/`)

The frames of a thread can be changed only while that thread's popover is open (decision 20), where
the popover offers Reply (the writable hooks of `installCommentThreads` in
`src/page/modules/commentThreads.ts`, as CR-589's grips), with comments shown (toolbar Comments on
and `preview.showComments` on, `SwRS-MDOKFSTUDIO-REVIEW-230`), in read mode and in edit mode (as
CR-590's decision 22), and never in an open block editor or in included content
(`[data-sphinx-preview-included]`, `SKIP` of `src/page/modules/commentPlan.ts`). Closing the popover
hides the grips and remove controls. With the popover closed, the frames behave as CR-590 says (a
press opens the popover; a drag on a saved frame draws a new frame for a new comment).

### The pictures an open thread can take frames on

With a thread's popover open, a picture is one **the open thread can take frames on** when it can
take frames (decision 14: CR-590's pictures, not broken, with a native size, not in included content
or an open block editor) and:

- the thread has a **found image target**: it is the target's picture, and the thread has fewer than
  20 frames (decision 15);
- the thread has **no target** (a whole-image thread): its markers wrap that one picture and nothing
  else: the picture alone in its paragraph, a `{figure}`, an `{image}`, or an `svg` block
  (decision 23). A whole-image thread whose markers wrap a paragraph with text, a container, or
  several pictures has no such picture;
- the thread has a **target not found**: it is a picture between the thread's markers.

A code thread (a thread with a code target) has none.

### Moving and resizing a frame (`commentPlacements.ts`, `reviewCommentStyles.ts`)

- While the popover of a thread with a found image target is open, each of its drawn frames shows
  eight grips (four corners, four edge middles) and a remove control (decision 22), and its outline
  is drawn as the frame being edited, apart from the other threads' frames.
- Dragging inside a frame moves it; dragging a corner grip resizes both sides that meet there,
  dragging an edge grip resizes that side. The frame follows the pointer live, converted to native
  coordinates with CR-590's conversion and rounded to two decimals (decision 9).
- A frame stays inside the picture's native bounds: a move stops at the picture's edges, a resize
  stops at the picture's edges. A resize stops at 8 by 8 CSS pixels as shown; a side already
  shorter than 8 CSS pixels as shown (a frame drawn on a picture now shown smaller) can be moved and
  the frame removed, and a resize can only lengthen that side, until 8 CSS pixels (decision 26). A
  frame drawn cut to a smaller picture (CR-590's decision 18) is written with its cut size when it
  is moved or resized.
- Releasing sends the thread's whole new target to the host: rank, `src` (or `picture="svg"` for an
  inline SVG picture, decision 21), native size, and every frame, including the frames not drawn
  (wholly outside a smaller picture), sent with their stored values (decision 25). Until the host
  answers, the frame stays at its new place; a refusal puts every frame back at the stored target
  and shows the reason as an alert, like a refused Resolve (`SwRS-MDOKFSTUDIO-REVIEW-086`).
  Releasing where the drag started sends nothing; a press released with no movement is a click and
  does nothing new with the popover open. Escape during a drag cancels it and sends nothing.
- Pressing a frame, a grip or a remove control does not close the popover, does not start a text
  selection, does not follow a link the image is inside (decision 13), and does not start the
  browser's own image drag. The popover stays open during and after the drag.
- A resolved thread's frames are drawn dotted (CR-590); their grips are offered where the popover
  offers Reply, as for an open thread.

### Removing a frame

- The remove control of a frame removes it at once and sends the new target. A refusal puts it back
  and shows the reason.
- The last frame of a thread offers no remove control (decision 22): a thread keeps at least one
  frame, as the format requires (CR-590: 1 to 20 frames). A frame not drawn counts (decision 25): a
  thread with one drawn frame and one frame not drawn offers a remove control on the drawn one.

### Drawing frames on an existing thread

- With the popover of a thread open, a press on a picture the open thread can take frames on, outside
  the thread's frames, never closes the popover (decision 24). A drag there draws a new frame, as
  CR-590's drawing does (8 by 8 CSS pixel minimum, converted to native coordinates); a frame smaller
  than 8 by 8 CSS pixels as shown is dropped and sends nothing; a press released with no movement
  does nothing. Releasing a frame sends the new target at once:
  - **thread with a found image target**: the new frame is added to the target, the other frames
    kept as stored (decision 25).
  - **whole-image thread** (no `<target>`, markers wrapping that one picture): the first frame drawn
    creates the thread's `<target>` on that picture, with its rank (`1`) and its `src` (or
    `picture="svg"`); later frames are added to it.
  - **thread with a target not found** (decision 6): the first frame drawn on a picture between the
    markers replaces the stored target with a new one on that picture (its rank, its `src` or
    `picture="svg"`, the one frame); the thread is found again: the "Target not found" line goes,
    the frame shows.
- Anywhere else (a picture outside the thread's markers, another picture between the markers of a
  thread with a found target, a picture of a whole-image thread whose markers wrap more than that
  picture, a picture that cannot take frames, a diagram, a frame of another thread on the same
  picture), a press is a press outside as today (`SwRS-MDOKFSTUDIO-REVIEW-218`): it closes the
  popover, or with a draft in the reply box asks Discard or Keep editing; that gesture draws no
  frame and moves none, for the open thread or for a new comment (decision 24).
- A move, resize, remove or new frame made while a draft is in the reply box keeps the draft.

### Host (`src/session/features/comments.ts`, `documentComments.ts`, `src/core/comments/`)

- CR-589's page message `previewCommentRetarget` gains the image kind: the thread id and an image
  target (rank, `src` for an image file or `picture="svg"` for an inline SVG picture, native size
  for the check only, 1 to 20 frames). `src/core/protocol/pageToHost.ts` validates its shape as
  CR-590 validates the image target of a create (`SwRS-MDOKFSTUDIO-REVIEW-054`: a thread id, rank at
  least 1, `src` not empty for an image file, a native width and height above 0, 1 to 20 frames, at
  most two decimals, `x` and `y` at least 0, `width` and `height` above 0) and drops a malformed
  one. Whether a frame lies inside the native size is not checked there (decision 25, next point).
  It is handled whatever revision of the document it names, as CR-589's code retarget.
- The host compares the sent frames with the stored target of the thread, in the open buffer:
  - a sent frame equal to a stored frame (same `x`, `y`, `width`, `height`) is untouched: it is
    written exactly as stored, byte for byte, and not checked against the sent native size, so a
    frame not drawn, or one cut by a picture now smaller, is kept (decision 25);
  - every other sent frame is changed or new: the host refuses when it does not lie inside the sent
    native size.
- The host writes, in one edit list, one undo step, through the existing path
  (`SwRS-MDOKFSTUDIO-REVIEW-228`), using CR-589's planner beside the target serialization of
  `src/core/comments/inFileFormat.ts`:
  - for a thread with an image target, found or not, the new image `<target>` in place of the old
    one, the untouched frames kept as stored;
  - for a whole-image thread, an image `<target>` inserted after the thread block's header line and
    before its first `<comment>`.
  The markers, the messages, the picture's Markdown and the rest of the document stay byte for byte
  the same, line endings kept.
- Before writing, the host refuses with "The document changed meanwhile. Try again."
  (`DOCUMENT_CHANGED` of `documentComments.ts`), writing nothing, when:
  - the document holds no thread with the sent id;
  - the thread is orphaned, or is a code thread (a thread with a code target);
  - the picture of the sent rank between the thread's markers, in the open buffer, does not exist,
    or does not have the sent `src`, or, for `picture="svg"`, is not an inline SVG picture;
  - the thread has a found image target and the sent target names another picture (another rank,
    `src` or `picture`): frames of a found target never leave their picture;
  - the thread has no target and its markers do not wrap that one picture and nothing else (the
    picture alone in its paragraph, a `{figure}`, an `{image}`, an `svg` block) (decision 23), as
    CR-589 refuses a whole-block thread on a container;
  - a changed or new frame lies outside the sent native size (decision 25).
  The other refusals and their texts are today's: an open edit, a read-only file, review comments
  turned off (`SwRS-MDOKFSTUDIO-REVIEW-230`), a thread block that is not valid (never rewritten).
- After the write, the threads are posted again as today; the target is found with its new frames.

### Render (`src/core/render/`)

Nothing changes in the rendered HTML: grips, remove controls and the frames are drawn by the page.

### Overlaps in batch-14

CR-586 changes `src/page/modules/` and `docs/user/review-comments.md`; CR-588, CR-589 and CR-590
change the same comment modules, `src/core/protocol/pageToHost.ts` and the same docs. This change
is stacked on CR-590 and rebases through it. `move-a-text-comment-edges` is next in the stack, on top
of this one, and may reuse the grips' styles.

## Out of scope

- Creating a comment with frames, showing frames, "Target not found": CR-590 (decision 18).
- Moving a frame or a target to a picture outside the thread's markers, or moving the markers.
- Moving all the frames of a found target to another picture between the markers (a not-found
  target can be replaced, decision 6).
- Removing the last frame to turn a thread back into a whole-image thread (decision 22).
- Frames on a whole-image thread whose markers wrap more than one picture (decision 23).
- Grips on diagram elements, Vega charts, diagram files shown as an image (decision 2), on a broken
  image or a picture with no native size (decision 14).
- Shapes other than rectangles, rotation, a text label inside a frame.
- A keyboard way to move, resize, remove or draw a frame (decision 19).
- Showing or editing frames in VS Code's text editor or in an export.
- Changing the picture or its source (decision 10); the review skill (decision 16); the writing
  skill (no rendered syntax changes).
- A thread of a `.comments.json` file: it takes no target.

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change", "Approved requirements") first.

- `StRS-MDOKFSTUDIO-REVIEW-003` is not changed: its sentence as CR-589 leaves it ("or moves its
  target") covers moving, resizing, removing and adding frames (decision 12).
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations, deriving from
  `StRS-MDOKFSTUDIO-REVIEW-003`):
  - changing frames: only while the popover is open, where Reply is offered, with comments shown;
    eight grips, move, corner and edge resize, the stops (picture bounds, 8 by 8 CSS pixels, a
    smaller frame only grown), native coordinates, live, send on release with every frame, a
    refusal puts back, Escape cancels, the popover stays open, a link not followed;
  - removing a frame: at once, the last frame not removable, a frame not drawn counting;
  - drawing frames on an existing thread: the pictures the open thread can take frames on; added to
    a found target on its picture only, up to 20; creating the target of a whole-image thread whose
    markers wrap that one picture only; replacing a not-found target; a press there never closing
    the popover; elsewhere a press outside drawing nothing; a draft kept;
  - the host's image retarget: `previewCommentRetarget` with an image target, its validation, any
    revision, untouched frames written as stored and not checked, changed or new frames checked
    against the sent native size, only the `<target>` written, one undo step, its refusals.
- SwRS to update, markers moved with the code: `SwRS-MDOKFSTUDIO-REVIEW-054` (validation of the
  image retarget), `-228` (a frame change is one undo step), `-230` (no grip, remove control or
  drawing with comments hidden; the retarget refused), `-218` (a press on a picture the open thread
  can take frames on does not close the popover; a frame change keeps the draft), `-021` (a press on
  a frame with the popover open starts a move, not a new popover), CR-589's SwRS on
  `previewCommentRetarget` and the host's retarget write (the image kind), and CR-590's SwRS on
  drawing frames (a drag with the popover open) and on "Target not found" for an image (gone after
  a new target is drawn); every SwRS whose `@implements_req` sits in a touched function is checked.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, glossary, changelog

- `docs/user/review-comments.md`: with the popover open, moving and resizing a frame, removing one
  (not the last), adding frames, narrowing a whole-image thread to frames (when its markers wrap
  only that picture), and replacing a not-found image target by drawing on the picture; the line of
  CR-590 saying that moving frames comes later is removed.
- Writing skill: unchanged, no rendered syntax changes. Review skill: unchanged (decision 16).
- `.agents/glossary/common.md`: "Grip" (CR-589) gains the frame's corner and edge grips.
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> image-comments`) and the PR.

## Evidence

Checks read the shipped files at the head under test (`docs/user/review-comments.md`,
`test/visual/fixtures/45-review-threads.md`), never a copy. A prepared text is used only for a
broken input (a thread block that is not valid), named as such.

- **Edit plan** (`test/core/comments/`): replacing an image target (a frame moved, one removed, one
  added) and inserting one into a whole-image thread change only the `<target>` element; markers,
  messages, the picture's Markdown, line endings and the rest of the document are byte for byte the
  same; an untouched frame, one written with a value the serializer would write otherwise (such as
  `10.5` against `10.50`) included, is kept byte for byte; replacing a not-found target by a target
  on another picture between the markers writes its rank and `src`; an inline SVG target keeps
  `picture="svg"`; a thread block that is not valid is not rewritten.
- **Message** (`test/core/protocol/`): `previewCommentRetarget` with an image target and each
  malformed field (rank 0, empty `src`, a native size of 0, no frame, 21 frames, a value with three
  decimals, a negative `x`, a `width` of 0, no thread id) is dropped; a well-formed one naming an
  older revision is accepted; a frame leaving the sent native size is not dropped there.
- **Page** (`test/page/modules/`):
  - a found image target shows no grip and no remove control with its popover closed, eight grips
    and a remove control per frame with it open; closing the popover hides them;
  - dragging inside a frame moves it and sends the whole target in native coordinates, a frame not
    drawn included with its stored values; a corner grip and an edge grip resize it; a move stops at
    the picture's edge; a resize stops at 8 by 8 CSS pixels; Escape cancels and sends nothing;
    releasing where the drag started sends nothing; a refusal puts the frames back and shows the
    reason; the popover stays open; on an image inside a link, a grip drag does not follow the link;
  - a frame shown 5 by 5 CSS pixels (the picture shown small) can be moved and removed; a resize
    that would shrink it moves nothing, a resize that grows it is sent;
  - the remove control removes a frame and sends the target; the last frame has none; with one
    drawn frame and one not drawn, the drawn one has a remove control;
  - with the popover open, a press on the target's picture outside the frames leaves the popover
    open; a drag there adds a frame; none past 20 frames;
  - on a whole-image thread whose markers wrap the picture alone, a `{figure}`, an `{image}` and an
    `svg` block, the first drag sends a target with rank `1` and the `src` (or `picture="svg"`); on
    one whose markers wrap a paragraph with text and the picture, a press on the picture closes the
    popover and draws nothing;
  - on a not-found thread a drag on a picture between the markers sends a new target;
  - with the popover open, a press on another picture between the markers of a found target, on a
    picture outside the markers, on a broken image, on a diagram-file image and on another thread's
    frame closes the popover (or asks Discard or Keep editing with a draft) and draws no frame;
  - a draft in the reply box is kept across a move, a remove and a new frame;
  - no grips with comments hidden, in an open block editor, in included content; grips in edit mode.
- **Real Chromium page** (`test/visual/capture_comment_checks.py`, Playwright Chromium): the same
  move of a frame at preview zoom 70 % and 200 %, and on an image shown with a `width` option,
  sends the same native frame (within rounding), on a PNG, an SVG file and an inline SVG picture.
- **Host** (`test/session/`, `src/host-memory/`): a move, a remove, an added frame, and a first
  frame on a whole-image thread each write the `<target>` in one undo step; a not-found target
  replaced; an untouched frame lying outside the sent native size (the picture replaced by a
  smaller one) is kept as stored while another frame is moved; refusals with their texts: an unknown
  thread id, a changed `src`, a rank naming no picture, `picture="svg"` on a rank that is an image
  file, a found target sent on another picture, a whole-image thread whose markers wrap a paragraph
  with text, a moved or new frame outside the sent native size, a code thread, an orphaned thread,
  an open edit, a read-only file, comments turned off.
- **Real VS Code** (`test/integration/`): open a thread with two frames, drag one, remove the other
  (the one left then offers no remove control), the file holds the new `<target>` and the image line
  unchanged, one undo restores it; change the image's address in the text editor, draw a frame on
  the picture with the popover open, the mention goes and the frame shows. These run in CI only on
  `main` or a dispatch: `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR is
  ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` shows CR-590's image thread with its popover
  open, grips and remove controls; the visual jobs run because `src/page/` changes.
- **Performance**: `SwRS-MDOKFSTUDIO-REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update` and `just preflight`.

## Questions for the Chief of Staff

None. Settled: at 20 frames a press on the picture outside the frames closes the popover; the page evidence states it.
