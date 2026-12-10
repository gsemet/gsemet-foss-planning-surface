# Comment one or several frames drawn on an image

Short name: `image-comments`. Repository: `markdown-okf-schema-studio`. Destination: batch-14
(answer 7). Second of the three change requests of answer 4 (code, then image, then diagram): it
reuses the `<target>` element that `comments-on-a-passage-of-a-code-block` (CR-588, part (1) of the
code split) defines, and adds the kind `image` to it. Base: the branch of CR-588, stacked on it in
batch-14; its place relative to `move-a-code-comment-target` is question 9.

## Goal

Today a reviewer can comment an image only as a whole: the selection must hold some text before or
after the image, the thread's markers go around the image (inline markers in a paragraph, block
markers around a `{figure}`), and the highlight is an outline around the whole picture. On a
screenshot or a photo the reviewer cannot say "this button, top right", only "this image".

After this change the reviewer draws one or several rectangular frames on an image and comments on
them (answer 3, "le ou les cadres"). The image and its Markdown are never altered: the thread's two
markers stay around the image, as today, and the thread block carries a `<target>` that lists the
frames precisely (answers 1 and 3). The preview draws the frames over the image, at the same place
whatever the size the image is shown at. When the image a thread points at can no longer be found,
the thread stays on the whole image with a "Target not found" mention, and the reviewer can move or
resize the frames afterwards (answer 6).

## Decisions of the grill (02-answers.md)

1. visuals-Q1, code: the commented content is not altered; the thread sits on the whole block and
   metadata in the thread points more precisely. Delivered by CR-588; this change follows the same
   principle and the same `<target>` element.
2. visuals-Q2, diagram: the target found by id, text or position in the source. Not in this change
   (answer 4); `comments-on-an-element-of-a-diagram` adds the kind `diagram`. A diagram drawn from a
   file shown as an image (a `.drawio`, `.excalidraw` or other diagram kind of
   `diagramKindOfImageUrl` in `src/core/render/diagramKinds.ts`) is a diagram, not an image here.
3. visuals-Q3, image: the comment is around the image, and the metadata points at one or several
   frames precisely. This is the change.
4. visuals-Q4: three change requests, code, then image, then diagram. This is the image one; it
   stacks on CR-588 for the format.
5. visuals-Q5: the code granularity (to the character). For an image the granularity is the frame,
   a rectangle in the image's own coordinates (see "The format").
6. visuals-Q6: a target that can no longer be found leaves the thread on the whole image with a
   "Target not found" mention, and the reviewer can move or resize the frames afterwards. Both
   halves are in this change (no split was decided for the image, unlike code; see question 8).
7. visuals-Q7: batch-14.

What CR-543 (`comment-threads-in-file`) and CR-588 settled still holds unless this specification
says otherwise: the `COMMENT` format, the states and orphan reasons, the writes through the editor
buffer as one undo step, the refusals and their texts, `preview.showComments`, a `<target>` of a kind
a Studio version does not know making the thread block "not valid" (shown orphaned, never
rewritten), and the rule that a thread is never re-attached to another block by a guess.

## The format: an image target in the thread block

The image keeps today's markers: inline markers around an image of a paragraph, heading, list item,
quote or table cell (the image rules of `src/core/comments/inFilePlacement.ts`: `imgAlone`,
`imageOrAutolinkEnd`), block markers on their own lines around a `{figure}` (`WHOLE_BLOCKS`) or an
`{image}` directive, as `planCreate` writes them today. The thread block gains one `<target>`
element of kind `image`, after its header line and before its first `<comment>`, as CR-588 places a
code target:

````markdown
Click <!-- COMMENT:t_9c8d7e6f:start -->![The settings page](images/settings.png)<!-- COMMENT:t_9c8d7e6f:end --> to open it.

<!-- COMMENT:t_9c8d7e6f:thread
<target kind="image" image="1" src="images/settings.png">
<frame x="62.5" y="4" width="30" height="12.25"/>
<frame x="5" y="80" width="20" height="10"/>
</target>
<comment id="c_1a2b3c4d" name="Ada" date="2026-12-10T13:00:00.000Z">
These two buttons should be aligned.
</comment>
-->
````

- **`kind`**: `image`.
- **`image`**: the 1-based rank, in source order, of the image among the images between the
  thread's two markers that can take an image target (see "Which images"). It is `1` when the
  markers wrap one image; it matters when they wrap a paragraph or a block with several images.
- **`src`**: the image's address as written in the source (`![…](src)`, `<img src="…">`, the
  argument of `{image}` or `{figure}`), escaped as an attribute value (`&amp;`, `&quot;`, `&lt;`).
  It is what tells whether the image is still the one the frames were drawn on (question 4).
- **`<frame>`**: one per frame, at least one, at most 20 (question 6). `x` and `y` are the top-left
  corner, `width` and `height` the size, each a percentage of the image's width or height as shown
  (0 to 100, at most two decimals, a `.` as decimal separator). A frame lies inside the image:
  `x + width` and `y + height` at most 100, `width` and `height` above 0. Percentages keep a frame on
  the same part of the picture whatever the size the image is shown at (the window, a `width`
  option, a `{figure}` scale).
- **At most one** `<target>` per thread. A thread block with no `<target>` is a whole-image thread,
  as today. Several threads on one image each have their own markers, thread block and target, as
  `planCreate` already writes them.
- Serialization beside CR-588's code target in `src/core/comments/inFileFormat.ts`; reading beside
  it in `src/core/comments/inFileThreads.ts`. An image `<target>` that cannot be read (an unknown
  attribute, `image` below 1, no `src`, no `<frame>`, more frames than the limit, a value that is
  not a number in range, a frame outside the image, text other than white space between frames, a
  second `<target>`, a `<target>` after a `<comment>`) makes the thread block "not valid", as an
  unreadable `<comment>` does today, so it is never rewritten (`FIX_THREAD_BLOCK`).
- The repair and move paths of CR-543 (`inFileRepair.ts`, `inFileMove.ts`) keep an image
  `<target>` byte for byte, as CR-588 requires for a code target.

## Which images

An image target can be drawn on, and the `image` rank counts:

- a Markdown image `![alt](src)` and a reference image `![alt][ref]`;
- a raw `<img>` tag the preview keeps;
- the picture of an `{image}` directive and of a `{figure}` directive.

Not counted and never framed (question 5 for the two marked "to confirm"):

- an image whose address is a diagram file (`diagramKindOfImageUrl`): the diagram change request;
- a picture drawn from an `svg` fence or a raw `<svg>` block (`src/core/render/svgPictures.ts`): it
  has no `src` (to confirm);
- an image in included content (`[data-sphinx-preview-included]`) or in an open block editor, as
  today (`SKIP`);
- an image that did not load (broken address): no frame can be drawn on it (to confirm).

## Finding the target again

On every read of the document (the debounced path of `src/session/features/comments.ts`), for an
anchored thread with an image target, the host resolves it and gives the thread one of two target
states:

- **found**: the image named by `image` between the thread's markers exists and its address equals
  `src`;
- **not found**: there is no such image between the markers (the image was removed, or replaced by
  text), or its address is no longer `src` (question 4).

The frames are never looked for in another image or another block, and a read never rewrites the
stored target. A thread whose markers are broken stays orphaned with its reason, as today; its
target is not resolved.

## What the reviewer sees and does

### Drawing frames (`src/page/modules/`)

The gesture that starts a frame, and how a second frame is added before the comment is written,
are questions 1 and 2; this section describes what follows from them, whatever the gesture.

- On an image that can take a target, with comments shown (`preview.showComments` on, toolbar
  Comments on, `REVIEW-230`), the reviewer draws a rectangle with the pointer; the frame shows while
  it is drawn and stays inside the image. A rectangle smaller than 8 by 8 CSS pixels as shown is not
  a frame (question 6).
- When the first frame is drawn, the Comment box opens (the compose box of `commentCompose.ts`, as
  for a selection); while it is open, more frames can be drawn on the same image (question 2), and a
  frame can be removed before saving. Cancel removes every drawn frame.
- Saving sends the image's rank between the markers the host will write, its `src`, the frames and
  the first message. The frames are converted to percentages of the image's shown size at that
  moment and rounded to two decimals.
- Not offered: on an image the reviewer cannot frame (see "Which images"), in an open block editor,
  with comments hidden. A create on a read-only file is refused by the host as today; the page has
  no read-only state (as CR-588's decision 22).
- Today's way to comment the whole image (a selection holding the image and some text) is
  unchanged.

### Showing the frames (`commentPlan.ts`, `commentPlacements.ts`, `reviewCommentStyles.ts`)

- A thread with a found image target draws its frames over the image, in the highlight colour,
  instead of today's outline around the whole image (`img[data-okf-comment-thread]` in
  `src/core/preview/styles/reviewCommentStyles.ts`); a resolved thread draws them dotted, as the
  outline is today. The frames follow the image when it is resized or reflowed, and never change
  its size, its place, the text around it or what "Copy as Markdown" and the export read.
- Pressing a frame opens the thread's popover, as a highlight does (`REVIEW-021`); a frame takes
  focus with Tab and opens the popover with Enter, as today's framed image does.
- Frames of several threads on one image are all drawn; pressing where two overlap opens the
  smaller one's thread.
- A thread with a target not found keeps today's outline around the whole image (or the badge on
  the block when no image is left between the markers) and its popover shows the line
  "Target not found: the framed image is no longer here." above the messages. It is not listed in
  the Orphaned comments box: the thread is anchored on its block, as CR-588's decision 12 says for
  code.

### Moving and resizing frames (answer 6)

- While a thread's popover is open, each of its frames shows a handle at each corner; dragging a
  corner resizes the frame, dragging inside the frame moves it, both kept inside the image and
  above the minimum size (question 3).
- For a thread whose target is not found because its image's address changed, the frames are drawn
  where they were stored, on the image now between the markers, so the reviewer can move or resize
  them; doing so writes the new `src` and the thread is found again (question 4).
- For a thread with no target (a whole-image thread from before this change), the reviewer can
  draw frames while its popover is open; they become its target (question 7).
- Releasing a handle sends the thread id and the whole new target (rank, `src`, frames) to the
  host. Until the host answers, the frame stays at its new place; a refusal puts it back and shows
  the reason as an alert, like a refused Resolve (`REVIEW-086`). Escape during a drag cancels it and
  sends nothing.

### Host (`src/session/features/comments.ts`, `documentComments.ts`, `src/core/comments/`)

- The create message carries the image target; `src/core/protocol/pageToHost.ts` validates it
  (rank at least 1, `src` not empty, 1 to the limit of frames, each in range and inside the image)
  and drops a malformed one, as for the other comment messages (`REVIEW-054`).
- Create writes today's markers around the image (or its block) and the thread block with its
  `<target>` and first message, in one edit list, one undo step, through the existing path. Before
  writing, the host checks that the image of that rank in the open buffer has the sent `src`;
  otherwise it refuses with CR-543's "The document changed meanwhile. Try again." The other
  refusals (open edit, read-only file, setting off) and their texts are today's.
- A new message, `previewCommentRetarget` (the name `move-a-code-comment-target` gives the code
  retarget; one message for both kinds if that change merges first, question 9), carries the thread
  id and the new image target. The host replaces only the `<target>` element, or inserts one into
  a thread without it, in one undo step; markers, messages and the rest of the document stay byte
  for byte the same. It refuses with "The document changed meanwhile. Try again." when the thread is
  not in the document or the image of that rank is not between its markers, and with today's texts
  for an open edit, a read-only file, comments turned off or a thread block that is not valid.
- Reply, Resolve, Reopen and Delete are unchanged and keep the `<target>`; Delete removes it with
  its block.
- `previewComments` carries, per thread, its target (`kind`, rank, frames) and `targetNotFound`
  when not found, as CR-588 does for a code target.

### Render (`src/core/render/`)

Nothing changes in the rendered HTML: the markers, the thread block and the image render as today.
The frames are drawn by the page.

### Review skill (`skills/review/`)

As CR-588 does for a code target (its decision 17): `scripts/comment.py` `list` shows, for a thread
with an image target, its `src`, its rank and its frames (`x y width height` in percent), in the text
output and in `--json`; `reply` keeps the `<target>` byte for byte; `SKILL.md` names the kind
`image` (frames, never written or edited by the agent). Question 10.

## Out of scope

- Frames on a diagram, a Vega chart, an `svg` picture or a diagram file shown as an image: the
  diagram change request (answer 4), unless question 5 says otherwise for `svg`.
- Shapes other than rectangles (ellipses, arrows, free drawing), a text label inside a frame.
- Changing the image file, or writing anything into it.
- Moving a thread to another image outside its markers, or moving its markers.
- Showing the frames in VS Code's text editor or in an export.
- A keyboard way to draw, move or resize a frame (question 3).
- A thread of a `.comments.json` file: it takes no target.

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change", "Approved requirements") first.

- Approved StRS altered, only with the owner's agreement (question 11):
  `StRS-MDOKFSTUDIO-REVIEW-003`. Its normative sentence starts "When a reviewer selects text in the
  preview and saves a comment"; a frame drawn on an image is not a selection of text. Proposed:
  "When a reviewer selects text or draws frames on an image in the preview and saves a comment, …
  or moves its target, …", the rest unchanged (the "or moves its target" words are written by
  `move-a-code-comment-target`), and in "Rationale and constraints" a line "A comment on an image
  can point at one or several frames of it, the image left unchanged." `approved_by` and
  `approved_at` are set as "Approved requirements" says, the PR body lists it under "Approved
  requirements changed", and the owner's review is requested.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations, deriving from
  `StRS-MDOKFSTUDIO-REVIEW-003`): the image target format and its validation; which images take it;
  finding it again (found, not found, never outside its markers); drawing frames and the Comment
  box; showing the frames (follow the image size, overlap, resolved, keyboard focus); "Target not
  found" for an image; moving and resizing frames and its message.
- SwRS to update, markers moved with the code: `REVIEW-021` (a frame opens the popover), `-038`
  (where a comment can start), `-049` (the frames sent), `-054` (validation of the create message),
  `-225` (the image `<target>` read), `-226` (images: markers around the image, target inside, image
  unchanged), `-227` (target states posted), `-228` (create and retarget one undo step), `-230` (no
  frame drawing or handles with comments hidden), `-233` (the comment CLI lists the frames), and
  CR-588's new SwRS on the target format and "Target not found" where they name the kind `code`
  only; every SwRS whose `@implements_req` sits in a touched function is checked.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, skill, glossary, changelog

- `docs/user/review-comments.md`: drawing frames on an image, several frames, moving and resizing
  them, the image `<target>` with the example above, "Target not found" for an image; the paragraph
  "An image has no text to highlight, so it gets a frame" is updated.
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row of
  `SKILL.md` and an example in `references/examples.md` with an image target, rendered by the skill
  test (markers hidden, thread block not a chip, image unchanged).
- Review skill: see "Review skill" above.
- `.agents/glossary/common.md`: new term "Comment frame" (a rectangle of an image target, in
  percent of the image); "Comment target" (CR-588) gains the image kind.
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> image-comments`) and the PR.

## Evidence

Every check reads the shipped files at the head under test (`references/examples.md`,
`docs/user/review-comments.md`, `skills/review/scripts/comment.py`,
`test/visual/fixtures/45-review-threads.md`), never a copy. A prepared text is used only for a broken
input (a `<target>` that cannot be read), named as such.

- **Format** (`test/core/comments/`): serialize and read round trip of a thread block with an image
  target of one and of 20 frames; a `src` holding `&`, `"`, `<`, spaces and non-ASCII characters
  comes back exactly; each unreadable form makes the block not valid; repair and move keep the
  `<target>` byte for byte.
- **Finding again** (core): found; not found when the image is removed, when it is replaced by text
  and when its address changes; `image="2"` in a paragraph with two images; a diagram-file image and
  an `svg` picture between the markers are not counted by the rank; an image with the same `src` in
  another block is never used.
- **Shipped examples**: a check reads the image `<target>` example of `docs/user/review-comments.md`
  and of the writing skill's `references/examples.md` at the head under test and asserts that its
  thread block is valid and its target found.
- **Edit plans** (core): create writes today's markers around an inline image, an `<img>` alone on
  its line, an `{image}` and a `{figure}`, with the target, the rest of the document byte for byte
  the same, line ending kept; a retarget changes only the `<target>` element.
- **Render invariance**: the document rendered with the thread equals the document rendered
  without it, marker elements removed, for each image form above.
- **Message** (`test/core/protocol/`): create and retarget messages with each malformed field (rank
  0, empty `src`, no frame, 21 frames, a negative or over-100 value, a frame leaving the image) are
  dropped.
- **Page** (`test/page/modules/`): drawing a frame on an image opens the Comment box and posts the
  rank, `src` and frames in percent; a second frame is added; a too small rectangle is not a frame;
  no frame on a diagram-file image, in included content, in an open block editor, with comments
  hidden; the frames of a found target are drawn at the same place after the image is shown at
  another width, and the image's size and the text around it are unchanged; pressing a frame and
  Enter on a focused frame open the popover; two overlapping threads open the smaller one; a
  not-found thread shows the outline and the mention, not an Orphaned entry; with the popover open,
  dragging a corner and the frame body send the new target, Escape cancels, a refusal puts the frame
  back.
- **Host** (`test/session/`, `src/host-memory/`): create with an image target and its refusals
  (changed `src`, a rank naming no image, open edit, read-only file, setting off) with their texts,
  one undo step; retarget writes only the `<target>`, its refusals; Reply, Resolve and Delete keep
  or remove it.
- **Review skill** (`test/build/test_review_skill.py`, `test/core/comments/reviewSkillReply.test.ts`):
  `comment.py list` (text and `--json`) shows the frames; `comment.py reply` into a thread with an
  image target keeps the `<target>`, and Studio reads the thread with the target found.
- **Real VS Code** (`test/integration/`): draw two frames on an image, Comment, save: the file holds
  the markers around the image, the target and the image line unchanged; resize a frame with the
  popover open, one undo restores the previous target; change the image's address in the text
  editor, the mention shows. These run in CI only on `main` or a dispatch:
  `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` gains an image thread with two frames, one
  with its popover and handles open, and a not-found one; the visual jobs run because `src/page/`
  changes.
- **Performance**: `REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update`, the writing skill test, and `just preflight`.

## Questions for the Chief of Staff

The grill holds only the seven answers common to the three change requests; every point below is a
behaviour the answers leave open. The specification above writes a proposal for each; none is a
decision until answered.

1. **The gesture that draws a frame.** Dragging on an image does nothing in the preview today. Is a
   frame drawn by a plain drag on the image whenever comments are shown (proposed), or only after a
   "Frame" button that shows when the pointer is over the image? An image inside a link
   (`[![alt](a.png)](url)`): does a drag draw a frame there too, a plain click still following the
   link?
2. **Several frames before the first message.** Answer 3 allows several frames per thread. Proposed:
   the first frame opens the Comment box and more frames can be drawn on the same image while it is
   open, each with a remove control. Is that the wanted way, or one frame per new thread and the
   others added afterwards with the popover open?
3. **Moving and resizing.** Proposed: with the popover open, corner handles resize a frame and a drag
   inside it moves it (as the code change's grips show only with the popover open). Can a frame be
   removed from an existing thread there, and does removing the last one turn the thread into a
   whole-image thread? No keyboard way, as for code?
4. **When is an image target "not found"?** Proposed: the image is gone from between the markers, or
   its address changed (a new screenshot under the same name keeps the frames). Should a changed
   address instead keep the frames on the new image and say nothing, or should a changed picture
   under the same address (other size or proportions) also count as "not found"? The latter needs
   the image's pixel size stored in the target.
5. **Which images.** Proposed: Markdown and reference images, `<img>`, `{image}`, `{figure}`. Do `svg`
   pictures (`svg` fence, raw `<svg>` block) take frames here, or with the diagram change? An image
   that failed to load: no frame (proposed), or frames on its placeholder?
6. **Limits.** Proposed: at most 20 frames per thread, a frame at least 8 by 8 CSS pixels as drawn,
   values with two decimals in percent. Routine for the Chief of Staff?
7. **Frames for an existing whole-image thread.** Proposed: with its popover open, drawing on the
   image adds frames that become its target (the "Set target" of the code change, for images). Wanted?
8. **One or two change requests.** Code was split into creation (CR-588) and moving or setting a
   target (`move-a-code-comment-target`). This specification keeps both halves for the image (answer
   6 in one change). Split the same way?
9. **Stack order and the retarget message.** Is this change stacked on CR-588 only, or on
   `move-a-code-comment-target` too? If on both, the image retarget reuses its
   `previewCommentRetarget` message with a `kind`; if not, this change adds the message and the code
   change reuses it.
10. **Review skill.** Same scope as CR-588's decision 17 (`list` shows the frames, `reply` keeps the
    target, `SKILL.md` names the kind)?
11. **Approved StRS.** Does the owner approve the new `StRS-MDOKFSTUDIO-REVIEW-003` text proposed
    under "Requirements" ("selects text or draws frames on an image", and the rationale line)?
