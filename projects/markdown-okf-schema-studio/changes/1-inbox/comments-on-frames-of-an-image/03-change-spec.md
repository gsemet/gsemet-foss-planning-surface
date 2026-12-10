# Comment one or several frames drawn on an image

Short name: `image-comments`. Repository: `markdown-okf-schema-studio`. Destination: batch-14
(answer 7). Second of the three change requests of answer 4 (code, then image, then diagram), and
the first of the two image change requests (image-comments-Q8): this one creates and shows frames;
`move-the-frames-of-an-image-comment` moves, resizes and removes them.

Stack in batch-14 (image-comments-Q9, spec critic F10): `move-a-code-comment-target` (CR-589),
then **this change**, then `move-the-frames-of-an-image-comment`, then `move-a-text-comment-edges`.
Base: the branch of CR-589, so this change reuses the `<target>` element of
`comments-on-a-passage-of-a-code-block` (CR-588) and adds the kind `image` to it. The headers of
`move-the-frames-of-an-image-comment` and `move-a-text-comment-edges` name the same order.

In this specification, "answer N" is entry N of the list "Answers" of `02-answers.md`,
"image-comments-QN" an entry of its "Questions of the specification" or of the Chief of Staff's
settled points, and "FN" a settled point of its "Spec critic" section.

## Goal

Today a reviewer can comment an image only as a whole: the selection must hold some text before or
after the image, the thread's markers go around the image (inline markers in a paragraph, block
markers around a `{figure}`), and the highlight is an outline around the whole picture. On a
screenshot or a photo the reviewer cannot say "this button, top right", only "this image".

After this change the reviewer draws one or several rectangular frames directly on a picture (an
image file, or an SVG picture written in the document) and comments on them (answer 3,
image-comments-Q1, image-comments-Q12). The picture and its Markdown are never altered: the frames
are an overlay drawn by the preview (image-comments-Q4), the thread's two markers stay around the
picture as today, and the thread block carries a `<target>` that lists the frames in the picture's
own (native) coordinates, so the preview zoom, the page width and margins, and the size the picture
is shown at never shift them (image-comments-Q1). When the picture a thread points at can no
longer be found, the thread stays on the whole picture with a "Target not found" mention
(answer 6); moving or resizing the frames afterwards is the next change request
(image-comments-Q8).

## Decisions of the grill (02-answers.md)

1. Answer 1, code: the commented content is not altered; the thread sits on the whole block and
   metadata in the thread points more precisely. Delivered by CR-588; this change follows the same
   principle and the same `<target>` element.
2. Answer 2, diagram: the target found by id, text or position. Not in this change (answer 4); the
   diagram change request adds its own kind. A diagram file shown as an image (a file kind of
   `diagramKindOfImageUrl` in `src/core/render/diagramKinds.ts`) is a diagram, not an image here.
3. Answer 3, image: the comment is around the image, and the metadata points at one or several
   frames precisely. This is the change.
4. Answer 4: three change requests, code, then image, then diagram. This is the image one.
5. Answer 5: the code granularity (to the character). For a picture the granularity is the frame,
   a rectangle in the picture's native coordinates (see "The format").
6. Answer 6: a target that can no longer be found leaves the thread on the whole picture with a
   "Target not found" mention. Its second half, "the user can move or resize the target
   afterwards", is `move-the-frames-of-an-image-comment` (image-comments-Q8).
7. Answer 7: batch-14.
8. Owner, 2026-12-10: precise targets cover images, and SVG inline or external, and code.
9. image-comments-Q1: frames are drawn directly on the picture; their coordinates are stored in
   the picture's native coordinates, converted from what the pointer sees so that zoom and page
   margins do not matter.
10. image-comments-Q4: overlay only, the picture is never changed. A file replaced under the same
    address keeps its frames; "Target not found" only when the picture is gone from between the
    markers or its address changed.
11. image-comments-Q8: two change requests, create then move, stacked in batch-14. Here: creating
    and showing frames, "Target not found". Moving, resizing, removing a frame of a saved thread,
    and drawing frames on an existing whole-image thread go to
    `move-the-frames-of-an-image-comment`.
12. image-comments-Q2 (Chief of Staff): several frames can be drawn while the Comment box is open.
    A plain click on an image inside a link still follows the link.
13. image-comments-Q5 (Chief of Staff), as changed by image-comments-Q12: an SVG file shown as an
    image and having a native size is in; an inline SVG picture (an `svg` fence or a raw `<svg>`
    block) is in, its frames in the picture's own units (image-comments-Q12 replaces the earlier
    exclusion); a picture with no native size is out. The other image kinds as proposed (Markdown
    and reference images, `<img>`, `{image}`, `{figure}`). A broken image takes no frame.
14. image-comments-Q6 (Chief of Staff): at most 20 frames per thread, a frame at least 8 by 8 CSS
    pixels as drawn, values with at most two decimals (also settled among the four points of the
    specification).
15. image-comments-Q9 (Chief of Staff): stacked on CR-589; the order above it is F10's (header).
16. image-comments-Q10 (Chief of Staff): same review-skill scope as CR-588 (its decision 17).
17. image-comments-Q11: `StRS-MDOKFSTUDIO-REVIEW-003` approved with "selects text or draws frames
    on an image" and the rationale line; its path S1 gains a step option (settled among the four
    points), listed under "Approved requirements changed" in the PR.
18. Settled (four points of the specification): a picture replaced by a smaller one keeps its
    frames, cut to the picture where they overlap it; a drag that starts on a saved frame while no
    popover is open draws a new frame.
19. F1: a frame wholly outside a smaller picture is not drawn, and the thread then shows the
    whole-image outline, as a thread without frames does.
20. F3: for a thread with frames, nothing else between its markers is marked (no word highlight, no
    outline on another picture), as CR-588 does for code.
21. F4: where the markers must widen to the whole top-level block, frames can still be drawn; the
    host works out the picture's rank between the markers from the picture the page points at.
22. F5: frames can be drawn in edit mode too; a click there keeps what edit mode does today.

What CR-543 (`comment-threads-in-file`), CR-588 and CR-589 settled still holds unless this
specification says otherwise: the `COMMENT` format, the states and orphan reasons, the writes
through the editor buffer as one undo step, the refusals and their texts, `preview.showComments`,
a `<target>` of a kind a Studio version does not know making the thread block "not valid" (shown
orphaned, never rewritten), and the rule that a thread is never re-attached to another block by a
guess.

## The format: an image target in the thread block

The picture keeps today's markers (the image rules of `src/core/comments/inFilePlacement.ts`:
`imgAlone`, `imageOrAutolinkEnd`): inline markers around an image of a paragraph, heading, list
item, quote or table cell; block markers on their own lines around a `{figure}` (`WHOLE_BLOCKS`)
or an `svg` fence (kind `code` in `WHOLE_BLOCKS`). Two placements are rules this change adds to
`SwRS-MDOKFSTUDIO-REVIEW-226` (F6; no test proves them today): an `{image}` directive and a raw
`<svg>` block take block markers on their own lines around the whole top-level block that holds
them. Where no inline marker fits, the markers widen to the whole top-level block, as `planCreate`
does today (decision 21).

The thread block gains one `<target>` element of kind `image`, after its header line and before
its first `<comment>`, where CR-588 places a code target:

````markdown
Click <!-- COMMENT:t_9c8d7e6f:start -->![The settings page](images/settings.png)<!-- COMMENT:t_9c8d7e6f:end --> to open it.

<!-- COMMENT:t_9c8d7e6f:thread
<target kind="image" image="1" src="images/settings.png">
<frame x="1210" y="36" width="388.5" height="96"/>
<frame x="64" y="702" width="260" height="88"/>
</target>
<comment id="c_1a2b3c4d" name="Ada" date="2026-12-10T13:00:00.000Z">
These two buttons should be aligned.
</comment>
-->
````

- **`kind`**: `image`.
- **`image`**: the 1-based rank, in source order, of the picture among the pictures between the
  thread's two markers that count (see "Which pictures"). It is `1` when the markers wrap one
  picture; it matters when they wrap a paragraph or a block with several. The rank is read from the
  source alone, so a picture counts whether or not it loads.
- **`src`**: for an image file, its address as written in the source (`![…](src)`, the definition
  of a reference image, `<img src="…">`, the argument of `{image}` or `{figure}`), written with
  `escapeAttribute` of `src/core/comments/inFileFormat.ts` like the other attributes (`&amp;`,
  `&lt;`, `&gt;`, `&quot;`), so it can hold neither `-->` nor a quote. It tells whether the picture
  is still the one the frames were drawn on (decision 10). For an inline SVG picture, see question 1.
- **`<frame>`**: one per frame, 1 to 20 (decision 14). `x` and `y` are the top-left corner,
  `width` and `height` the size, in the picture's native coordinates (see "Native size"), with at
  most two decimals and a `.` as decimal separator. `x` and `y` are 0 or more, `width` and `height`
  above 0. The native size is not stored: a picture replaced under the same address keeps its
  frames (decision 10), drawn as "Showing the frames" says when it is smaller.
- **At most one** `<target>` per thread. A thread block with no `<target>` is a whole-image thread,
  as today. Several threads on one picture each have their own markers, thread block and target, as
  `planCreate` already writes them.
- Serialization beside CR-588's code target in `src/core/comments/inFileFormat.ts`; reading beside
  it in `src/core/comments/inFileThreads.ts`. An image `<target>` that cannot be read (an unknown
  attribute, `image` below 1, no `src` or an empty one for an image file, no `<frame>`, more than
  20, an unknown attribute of a `<frame>`, a value that is not a number or has more than two
  decimals, a negative `x` or `y`, a `width` or `height` of 0 or less, text other than white space
  between frames, a second `<target>`, a `<target>` after a `<comment>`) makes the thread block
  "not valid", as an unreadable `<comment>` does today, so it is never rewritten
  (`FIX_THREAD_BLOCK`).
- The repair and move paths of CR-543 (`inFileRepair.ts`, `inFileMove.ts`) keep an image
  `<target>` byte for byte, as CR-588 requires for a code target.

## Which pictures

These pictures count for the `image` rank, and can take frames when they are shown:

- a Markdown image `![alt](src)` and a reference image `![alt][ref]`;
- a raw `<img>` tag the preview keeps;
- the picture of an `{image}` directive and of a `{figure}` directive;
- any of the above whose file is an SVG (`.svg`), shown as an image (decision 13);
- an inline SVG picture: an `svg` fence or a raw `<svg>` block that the preview draws
  (`src/core/render/svgPictures.ts`) (decision 13). It is a picture here, not code: CR-588's code
  target does not apply to an `svg` fence. Today `SKIP` of `src/page/modules/commentPlan.ts` skips
  `svg`; drawing frames on such a picture does not change what a text selection does there.

Never counted and never framed:

- an image whose address is a diagram file (`diagramKindOfImageUrl`): the diagram change request;
- a `<svg>` inside a sentence, which the preview drops; a raw `<svg>` the sanitizer refuses, which
  stays a code block.

Counted, but no frame can be drawn on them:

- an image that did not load (a broken address) (decision 13);
- a picture with no native size (see "Native size") (decision 13);
- a picture in included content (`[data-sphinx-preview-included]`) or in an open block editor, as
  today (`SKIP` in `src/page/modules/commentPlan.ts`).

## Native size

The native size is what the page measures on the shown picture, never a value read from the file
or the source by the extension (decision 9, F9):

- an image file, SVG files included: `naturalWidth` and `naturalHeight` of the `<img>`. An SVG
  file with a width and a height, or with only a `viewBox`, has the size the page measures; one
  that measures 0 in either has no native size.
- an inline SVG picture: the width and height of its `viewBox` (`viewBox.baseVal` of the drawn
  `<svg>`), in the picture's own units (image-comments-Q12); with no `viewBox`, its `width` and
  `height` attributes when both are plain numbers or `px` lengths; otherwise it has no native size.
  Frame coordinates are measured from the top-left corner of the `viewBox` (question 2).

Which SVG files measure a size in Chromium is proved by a real Chromium page test (see
"Evidence"), not assumed.

## Finding the target again

On every read of the document (the debounced path of `src/session/features/comments.ts`), for an
anchored thread with an image target, the host resolves it and gives the thread one of two target
states:

- **found**: the picture of rank `image` between the thread's markers exists and its address equals
  `src` (for an inline SVG picture, see question 1);
- **not found**: there is no such picture between the markers (it was removed, or replaced by
  text), or its address is no longer `src` (decision 10).

The frames are never looked for in another picture or another block, and a read never rewrites
the stored target. A thread whose markers are broken stays orphaned with its reason, as today; its
target is not resolved. Whether the picture loads is not part of the target state: a found thread
whose image fails to load keeps today's outline, with no frames drawn.

## What the reviewer sees and does

### Drawing frames (`src/page/modules/`)

- On a picture that can take frames (see "Which pictures"), with comments shown
  (`preview.showComments` on, toolbar Comments on, `REVIEW-230`), in read mode and in edit mode
  (decision 22), the reviewer draws a rectangle by dragging with the pointer directly on the
  picture (decision 9); the frame shows while it is drawn and stays inside the picture. A press
  released with no movement is a click: it does what a click does there today (an image inside a
  link follows the link, decision 12; a picture with a thread opens its popover; in edit mode, what
  edit mode does today, decision 22). The browser's own image drag is not started. A rectangle
  smaller than 8 by 8 CSS pixels as shown is not a frame and is dropped (decision 14). A drag that
  starts on a saved frame while no popover is open draws a new frame (decision 18).
- The pointer's place is converted to native coordinates against the picture's drawn area (its
  content box, without border or padding) at that moment: native = (pointer − drawn origin) ×
  native size ÷ drawn size, for each axis, rounded to two decimals. For an inline SVG picture
  drawn with `preserveAspectRatio` other than `none`, the drawn area is the box the `viewBox` is
  fitted into. The conversion takes the preview zoom (`--sphinx-preview-zoom` of
  `src/page/modules/viewControls.ts`, 70 % to 200 %), the page width mode, the margins, a `width`
  or `scale` option and the device pixel ratio into account by measuring the drawn box, never by
  assuming one of them (decision 9).
- When the first frame is drawn, the Comment box opens (the compose box of `commentCompose.ts`, as
  for a selection). While it is open, more frames can be drawn on the same picture, up to 20, and
  each drawn frame has a remove control (decision 12). Removing the last frame closes nothing: the
  box stays open with no frame, and Save is not offered until a frame is drawn again. Cancel,
  Escape or a press outside (`REVIEW-218`, a typed draft asked about as today) removes every drawn
  frame. Drawing on another picture while the box is open draws no frame.
- Saving sends the picture's rank among the counted pictures of its top-level block, its `src` (or
  what question 1 settles for an inline SVG picture), its native size (for the host's check only,
  not stored), the frames and the first message. The host works out the `image` rank between the
  markers it writes from that rank, inline or widened (decision 21).
- Not offered: on a picture that cannot take frames (see "Which pictures"), in an open block
  editor, with comments hidden. A create on a read-only file is refused by the host as today; the
  page has no read-only state (as CR-588's decision 22).
- Today's way to comment the whole image (a selection holding the image and some text) is
  unchanged and still writes no `<target>`.

### Showing the frames (`commentPlan.ts`, `commentPlacements.ts`, `reviewCommentStyles.ts`)

- A thread with a found image target draws its frames as an overlay over the picture, in the
  highlight colour, instead of today's outline around the whole image
  (`img[data-okf-comment-thread]` in `src/core/preview/styles/reviewCommentStyles.ts`); a resolved
  thread draws them dotted, as the outline is today. Nothing else between its markers is marked
  (decision 20). Each frame is placed by converting its native coordinates back to the picture's
  drawn box, so it covers the same part of the picture at every zoom, width mode and shown size,
  and follows the picture when it is resized or reflowed.
- A picture now smaller than its frames (replaced under the same address, decision 10): each frame
  that overlaps the picture is drawn cut to it; a frame wholly outside it is not drawn, and the
  thread then also shows today's whole-image outline (decisions 18 and 19).
- The overlay never changes the picture's size, its place, the text around it, or what the copy of
  a selection as Markdown (`src/core/mapping/rawCopy*.ts`) and Export to HTML
  (`src/page/modules/exportSnapshot.ts`) give (decision 10, F11).
- Pressing a frame opens the thread's popover, as a highlight does (`REVIEW-021`); a frame takes
  focus with Tab and opens the popover with Enter, as today's framed image does.
- Frames of several threads on one picture are all drawn; pressing where two overlap opens the
  smaller one's thread.
- A thread with a target not found keeps today's outline around the whole picture (or the badge on
  the block when no picture is left between the markers), and its popover shows the line
  "Target not found: the framed image is no longer here." above the messages. It is not listed in
  the Orphaned comments box: the thread is anchored on its block, as CR-588 does for code.
- No handle, move or resize on a frame in this change (decision 11).

### Host (`src/session/features/comments.ts`, `documentComments.ts`, `src/core/comments/`)

- The create message carries the image target; `src/core/protocol/pageToHost.ts` validates it
  (rank at least 1, `src` not empty for an image file, a native width and height above 0, 1 to 20
  frames, each value with at most two decimals, `x` and `y` at least 0, `width` and `height` above
  0, each frame inside the sent native size) and drops a malformed one, as for the other comment
  messages (`REVIEW-054`).
- Create writes the markers (see "The format") and the thread block with its `<target>` and first
  message, in one edit list, one undo step, through the existing path. Before writing, the host
  checks that the picture of that rank in the open buffer has the sent `src`; otherwise it refuses
  with CR-543's "The document changed meanwhile. Try again." The other refusals (open edit,
  read-only file, setting off) and their texts are today's.
- Reply, Resolve, Reopen and Delete are unchanged and keep the `<target>`; Delete removes it with
  its block. CR-589's `previewCommentRetarget` is not extended here: an image target is moved by
  `move-the-frames-of-an-image-comment`.
- `previewComments` carries, per thread, its target (`kind`, rank, `src`, frames) and
  `targetNotFound` when not found, as CR-588 does for a code target.

### Render (`src/core/render/`)

Nothing changes in the rendered HTML: the markers, the thread block and the picture render as
today. The frames are drawn by the page.

### Review skill (`skills/review/`, decision 16)

As CR-588 does for a code target: `scripts/comment.py` `parse_messages` skips the `<target>`
element; `list` shows, for a thread with an image target, its `src`, its rank and its frames
(`x y width height` in native coordinates), in the text output and in `--json`; `reply` keeps the
`<target>` byte for byte; `SKILL.md` names the kind `image` (frames in native coordinates, never
written or edited by the agent).

### Overlaps in batch-14

CR-586 changes `src/core/comments/inFilePlacement.ts`, `docs/user/review-comments.md`, the writing
skill's `references/examples.md` and `SwRS-MDOKFSTUDIO-REVIEW-226`; CR-587 changes
`skills/review/SKILL.md` and `test/build/test_review_skill.py`; CR-588 and CR-589 change the same
comment modules and `StRS-MDOKFSTUDIO-REVIEW-003`. This change rebases on whichever merges first.

## Out of scope

- Moving, resizing or removing a frame of a saved thread, and drawing frames on an existing
  whole-image thread: `move-the-frames-of-an-image-comment` (decision 11).
- Frames on a diagram, a Vega chart or a diagram file shown as an image (decision 2), and on a
  picture with no native size (decision 13).
- Shapes other than rectangles (ellipses, arrows, free drawing), a text label inside a frame.
- Changing the picture or its source, or writing anything into it (decision 10).
- Moving a thread to another picture outside its markers, or moving its markers.
- Showing the frames in VS Code's text editor or in an export.
- A keyboard way to draw a frame.
- A thread of a `.comments.json` file: it takes no target.

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change", "Approved requirements") first.

- Approved StRS altered, with the owner's agreement (decision 17):
  `StRS-MDOKFSTUDIO-REVIEW-003`
  (`requirements/tiers/strs/review-annotations/StRS-MDOKFSTUDIO-REVIEW-003.md`), on top of the
  text CR-588 and CR-589 leave.
  - Normative sentence and `description`: "When a reviewer selects text in the preview and saves a
    comment, …" becomes "When a reviewer selects text or draws frames on an image in the preview
    and saves a comment, …", the rest (CR-589's "or moves its target" included) unchanged.
  - Rationale and constraints: a new line "A comment on an image can point at one or several
    frames of it, the image left unchanged."
  - Path S1: an option on step 1 naming the new SwRS on drawing frames (decision 17).
  - `approved_by` and `approved_at` are set again as "Approved requirements" says; the PR body
    lists it under "Approved requirements changed", and the owner's review is requested.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations, deriving from
  `StRS-MDOKFSTUDIO-REVIEW-003`): the image target format and its validation (native coordinates,
  two decimals, 1 to 20 frames, `src` escaped); which pictures count and which take frames, inline
  SVG pictures included; the native size as the page measures it; finding it again (found, not
  found, never outside its markers, the load state not part of it); drawing frames (the drag, read
  and edit mode, the click kept, the 8 by 8 minimum, the conversion to native coordinates, several
  frames and their remove control while the Comment box is open, Cancel, a drag on a saved frame,
  widened markers); showing the frames (same place at every zoom and size, picture, text, copy and
  export unchanged, nothing else marked, a smaller picture, overlap, resolved, keyboard focus);
  "Target not found" for an image, not in the Orphaned comments box.
- SwRS to update, markers moved with the code: `REVIEW-021` (a frame opens the popover), `-038`
  (where a comment can start: a drag on a picture), `-049` (the frames sent), `-054` (validation of
  the create message), `-218` (Cancel and Escape drop the drawn frames), `-225` (the image
  `<target>` read and written), `-226` (pictures: markers around the picture, target inside,
  picture unchanged; the new placements of an `{image}` directive and a raw `<svg>` block, F6),
  `-227` (target states posted), `-228` (create with an image target, one undo step), `-230` (no
  frame drawing with comments hidden), `-233` (the comment CLI lists the frames and keeps them on
  reply), and CR-588's new SwRS on the target format and "Target not found" where they name the
  kind `code` only; every SwRS whose `@implements_req` sits in a touched function is checked.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, skill, glossary, changelog

- `docs/user/review-comments.md`: drawing frames on a picture, several frames, which pictures take
  them (inline SVG included), the image `<target>` with the example above and its native
  coordinates, a smaller replaced picture, "Target not found" for an image, and that moving frames
  comes later; the paragraph "An image has no text to highlight, so it gets a frame" is updated (a
  whole-image thread keeps its outline).
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row of
  `SKILL.md` and an example in `references/examples.md` with an image target, rendered by the skill
  test (markers hidden, thread block not a chip, picture unchanged).
- Review skill: see "Review skill" above.
- `.agents/glossary/common.md`: new term "Comment frame" (a rectangle of an image target, in the
  picture's native coordinates, drawn as an overlay); "Comment target" (CR-588) gains the image
  kind.
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> image-comments`) and the PR.

## Evidence

Every check reads the shipped files at the head under test (`references/examples.md`,
`docs/user/review-comments.md`, `skills/review/scripts/comment.py`,
`test/visual/fixtures/45-review-threads.md`), never a copy. A prepared text is used only for a
broken input (a `<target>` that cannot be read), named as such.

- **Format** (`test/core/comments/`): serialize and read round trip of a thread block with an image
  target of one and of 20 frames, values with 0, 1 and 2 decimals; a `src` holding `&`, `"`, `<`,
  `>`, `-->`, spaces and non-ASCII characters is written escaped (no `-->` and no bare `"` in the
  block) and comes back exactly; each unreadable form listed in "The format" makes the block not
  valid; repair and move keep the `<target>` byte for byte.
- **Finding again** (core): found; not found when the picture is removed, when it is replaced by
  text and when its address changes; found when only the file behind the address changed (no
  source change); `image="2"` in a paragraph with two images; an inline SVG picture counted by the
  rank; a diagram-file image and a `<svg>` inside a sentence not counted; a picture with the same
  `src` in another block is never used.
- **Shipped examples**: a check reads the image `<target>` example of
  `docs/user/review-comments.md` and of the writing skill's `references/examples.md` at the head
  under test and asserts that its thread block is valid and its target found.
- **Edit plans** (core, `test/core/comments/inFilePlacement.test.ts` and beside it): create writes
  the markers of "The format" around an inline image, a reference image, an `<img>` alone on its
  line, an `{image}` (the rule added to `REVIEW-226`), a `{figure}`, an `svg` fence and a raw
  `<svg>` block (the rule added to `REVIEW-226`), with the target, the rest of the document byte for
  byte the same, line ending kept; in a block where the markers widen, a create on the second of
  two images with the same address writes `image="2"` (decision 21).
- **Render invariance**: the document rendered with the thread equals the document rendered
  without it, marker elements removed, for each picture form above.
- **Copy and export** (F11): the copy of a selection as Markdown and Export to HTML give the same
  output for a document with and without a thread with frames, marker elements and the thread
  block aside as today.
- **Message** (`test/core/protocol/`): create messages with each malformed field (rank 0, empty
  `src`, a native size of 0, no frame, 21 frames, a value with three decimals, a negative `x`, a
  `width` of 0, a frame leaving the sent native size) are dropped.
- **Page** (`test/page/modules/`): dragging on an image opens the Comment box and posts the rank,
  `src`, native size and frames in native coordinates; a second frame is added and one is removed
  before Save; Cancel and Escape drop them; a too small rectangle is not a frame; a click on an
  image inside a link follows the link and draws nothing; a drag on a saved frame with no popover
  open draws a new frame; frames are drawn in edit mode and a click there does what it does today;
  no frame on a diagram-file image, a broken image, in included content, in an open block editor,
  with comments hidden; a thread with frames marks nothing else between its markers; pressing a
  frame and Enter on a focused frame open the popover; two overlapping threads open the smaller
  one; a frame partly outside a smaller picture is cut, one wholly outside is not drawn and the
  outline shows; a not-found thread shows the outline and the mention, not an Orphaned entry.
- **Real Chromium page** (`test/visual/capture_comment_checks.py`, Playwright Chromium, F9): the
  native size the page measures for an SVG file with width and height, an SVG file with only a
  `viewBox`, an SVG file with neither, an inline SVG with a `viewBox` and one with neither; the
  pictures that measure no size take no frame. The same drag at preview zoom 70 % and 200 % (F8),
  in each width mode and on an image shown with a `width` option posts the same native frame
  (within rounding), on a PNG, an SVG file and an inline SVG; the frames of a found target cover the
  same native area at 70 % and 200 % and at two widths, and the picture's size and the text around
  it are unchanged.
- **Host** (`test/session/`, `src/host-memory/`): create with an image target and its refusals
  (changed `src`, a rank naming no picture, open edit, read-only file, setting off) with their
  texts, one undo step; Reply, Resolve and Delete keep or remove the `<target>`.
- **Review skill** (`test/build/test_review_skill.py`,
  `test/core/comments/reviewSkillReply.test.ts`): `comment.py list` (text and `--json`) shows the
  frames; `comment.py reply` into a thread with an image target keeps the `<target>`, and Studio
  reads the thread with the target found.
- **Real VS Code** (`test/integration/`): draw two frames on an image, Comment, save: the file holds
  the markers around the image, the target in native coordinates and the image line unchanged; one
  undo removes the thread; change the image's address in the text editor, the mention shows. These
  run in CI only on `main` or a dispatch: `gh workflow run ci.yml --ref <branch> -f heavy=true`
  before the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` gains an image thread with two frames, an
  inline SVG thread with one frame, a resolved one and a not-found one, shot at zoom 70 % and
  200 %; the visual jobs run because `src/page/` changes.
- **Performance**: `REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update`, the writing skill test, and
  `just preflight`.

## Questions for the Chief of Staff

1. An inline SVG picture has no address, so `src` cannot tell whether it is still the one the
   frames were drawn on. Proposed: its target writes `picture="svg"` in place of `src`, and it is
   found when the picture of that rank between the markers is an inline SVG picture; an edit of the
   SVG's text keeps its frames, as a file replaced under the same address does (decision 10). Or
   should a change of its text (or of its `viewBox`) make the target not found?
2. Frames on an inline SVG picture are "in the picture's own units" (image-comments-Q12). Proposed:
   measured from the top-left corner of its `viewBox`, so `x` and `y` stay 0 or more even when the
   `viewBox` starts at negative values. Or the SVG's raw user coordinates, which can be negative
   (then `x` and `y` lose their "0 or more" rule for this kind)?
