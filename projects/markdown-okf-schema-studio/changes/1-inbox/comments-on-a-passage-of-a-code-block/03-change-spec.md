# Comment an exact passage inside a code block

Short name: `code-comments`. Repository: `markdown-okf-schema-studio`, base `origin/main`.
Destination: batch-14 (answer 7). First of three change requests: this one sets the target format
that `comments-on-frames-of-an-image` and `comments-on-an-element-of-a-diagram` reuse (answer 4).

## Goal

Today a review comment cannot be started inside a code block: the Comment button is absent over
code, and a selection that reaches a code block widens to the whole block, shown with a badge. The
reviewer cannot say "this argument, on line 3", only "this block".

After this change a reviewer selects any passage inside a code block, to the character, and
comments on it. The code is never altered: the thread's two markers stay around the whole block,
as today, and the thread block carries a target that names the exact passage (answers 1 and 5). The
preview highlights exactly that passage inside the code. When the code moves, the highlight follows
the passage; when the passage can no longer be found, the thread stays on the whole block with a
"target not found" mention (answers 6 and 12). The reviewer moves or resizes the target by dragging
the ends of its highlight (answers 6 and 10), and gives a not-found or whole-block thread a new
target with "Set target" from a selection (answer 13).

## Decisions of the grill (02-answers.md)

1. Q1, code: the commented content is not altered. The thread sits on the whole block (markers
   around it) and metadata in the thread points at the precise passage.
2. Q2, diagram: same principle, the target found by id, text or position. Not in this change
   (answer 4); it binds the format only in that the format must leave room for it.
3. Q3, image: same principle, one or several frames. Not in this change (answer 4); same remark.
4. Q4: three change requests, code first, then image, then diagram. This one defines the target
   format; the two others add their own target kinds to it.
5. Q5: the code target is the exact passage, to the character.
6. Q6: a target that can no longer be found leaves the thread on the whole block with a "target not
   found" mention; the user can move or resize the target afterwards.
7. Q7: the three change requests join batch-14.
8. code-comments-Q1: the owner approves the new text of `StRS-MDOKFSTUDIO-REVIEW-003` as written
   under "Requirements".
9. code-comments-Q2: a Studio version older than this change shows such a thread as orphaned
   ("not valid"), never rewritten; acceptable.
10. code-comments-Q3: the target is moved or resized by dragging the ends of its highlight, not by a
    Move target button.
11. code-comments-Q4: when the passage occurs several times in the block and none at the stored
    position, the occurrence nearest to the stored position is the target, not "not found".
12. code-comments-Q5: "Target not found" shows as the badge on the block and a line in the popover;
    the thread is not listed in the Orphaned comments box.
13. code-comments-Q6: with a thread's popover open, selecting a passage in its code block offers
    "Set target". It applies to a thread whose target is not found and to a whole-block thread on a
    code block.
14. Settled by the Chief of Staff: two occurrences at an equal distance from the stored position,
    the one after is taken.

What CR-543 (`comment-threads-in-file`) settled still holds unless this specification says
otherwise: the `COMMENT` format, the states and orphan reasons, the writes through the editor buffer
as one undo step, the refusals and their texts, `preview.showComments`, and the rule that a thread
is never re-attached to another block by a guess (answer 11 picks among occurrences inside the
thread's own block only).

## The format: a target in the thread block

The code block keeps today's block markers on their own lines (`WHOLE_BLOCKS` of
`src/core/comments/inFilePlacement.ts`). The thread block gains one `<target>` element, after its
header line and before its first `<comment>`:

````markdown
<!-- COMMENT:t_1a2b3c4d:start -->

```python
def area(width, height):
    return width * height
```

<!-- COMMENT:t_1a2b3c4d:end -->

<!-- COMMENT:t_1a2b3c4d:thread
<target kind="code" block="1" start="2:12" end="2:25">
width * height
</target>
<comment id="c_5e6f7a8b" name="Ada" date="2026-12-10T13:00:00.000Z">
Should this round the result?
</comment>
-->
````

- **`kind`**: `code`. The image and diagram change requests add their own kinds. A kind this
  version does not know makes the thread block "not valid"; so does any `<target>` for a Studio
  version older than this change, which therefore shows the thread orphaned and never rewrites it
  (answer 9).
- **`block`**: the 1-based rank, in source order, of the code block among the code blocks between
  the thread's two markers. It is `1` when the markers wrap one code block; it is needed when the
  markers widen to a top-level container (an admonition, a list, a quote) that holds several code
  blocks.
- **`start`** and **`end`**: `line:column` of the first and of the last selected character, both
  included, 1-based, counted in the block's content as the preview shows it: the lines between the
  fences (or of an indented block, or of a `{code-block}` body), without the container's indentation
  or `>` prefixes and without the fence and option lines. A column counts Unicode code points, so
  an agent counting characters gets the same number as the Studio. A target spans one or several
  lines; a line break inside it is part of the passage.
- **Body**: the exact selected text, escaped as a message body (`&amp;`, `&lt;`, `&gt;`), lines
  joined by the document's line ending. It is what finds the passage again.
- **At most one** `<target>` per thread for kind `code` (answer 5: "the exact passage"). A thread
  block with no `<target>` is a whole-block thread, as today.
- **Several threads on one code block** (answer 1, "le ou les thread"): each thread has its own pair
  of block markers around the block and its own thread block and target, written by the existing
  `planCreate` placement (`blockOffset` already steps over the thread blocks and end markers that
  follow).
- Serialization lives beside `serializeThreadBlock` in `src/core/comments/inFileFormat.ts`; reading
  beside `readThreadBlock` in `src/core/comments/inFileThreads.ts`. A `<target>` whose attributes
  cannot be read (unknown attribute, `block` below 1, a position that is not `line:column`, `end`
  before `start`) makes the thread block "not valid", as an unreadable `<comment>` does today, so
  it is never rewritten (`FIX_THREAD_BLOCK`).

## Finding the target again

On every read of the document (the debounced path of `src/session/features/comments.ts`), for an
anchored thread with a code target, the host resolves the target in the code block named by `block`
and gives the thread one of two target states:

- **found**:
  - the target text is in that block at `start`; or
  - it is not there but occurs elsewhere in that block: the occurrence nearest to the stored
    position is used (answer 11). Distance is the number of code points between the stored `start`
    and the occurrence's first character in the block's text. One occurrence is the case of the code
    having moved; several are resolved the same way. Two occurrences at the same distance, one
    before and one after the stored position: the one after is used (answer 14).
- **not found**: the block named by `block` is missing or is no longer a code block, or the text
  does not occur in that block.

The search stays inside the thread's own code block: a target is never looked for in another block.
The stored target is never rewritten by a read; only an action of the reviewer changes it (create,
or dragging an end of the highlight). A thread whose markers are broken stays orphaned with its
reason as today; its target is not resolved.

## What the reviewer sees and does

### Page (`src/page/modules/`)

- `commentCompose.ts`: a non-collapsed selection whose two ends are inside the content of the same
  code block (`pre > code`, its `.myst-code-line` spans of `src/core/render/highlight.ts`) offers the
  Comment button and Cmd/Ctrl+Alt+M. The page sends the block's rank and the selected passage as
  `line:column` positions in the block's text, with the text itself (each `.myst-code-line` carries
  its text and its newline, so the text of the block is its source text). Line numbers and the
  filename label are not part of the text. A selection that starts or ends outside the code block
  behaves as today.
- Not offered: in a diagram fence (`mermaid`, PlantUML, Vega and the other diagram figures, the
  diagram change request), in math, in `{literalinclude}` output (its text is in another file), in an
  open block editor, with `preview.showComments` off, in a read-only preview. These keep today's
  behaviour.
- `commentPlan.ts` and `commentPlacements.ts`: a thread with a found target highlights exactly the
  target's characters inside the code, across token spans and lines, without changing the code's
  text content (copy button, find, Copy as Markdown read the same text). The highlight opens the
  popover like any other highlight (`REVIEW-021`). Code is otherwise still skipped (`SKIP`) for text
  threads.
- **Dragging the ends** (answer 10): a found code target's highlight shows a grip at its first and at
  its last character while the pointer is over the highlight or its popover is open. Dragging a grip
  moves that end, snapped to character boundaries of the same code block; the other end stays.
  Dragging the start past the end (or the reverse) swaps them, so the target is never empty. The
  dragged range is shown live; on release, if the range changed, the page posts
  `previewCommentRetarget` with the new positions and text; Escape during the drag cancels it. A grip
  cannot leave the code block: past its edge the end stays on the block's first or last character.
  The grips are not shown with `preview.showComments` off, in a read-only preview, in an open block
  editor, or for a thread whose block is not valid.
- A thread with a target not found shows today's badge on the block; its popover shows the line
  "Target not found: the commented passage is no longer in this code block." above the messages
  (answer 12). It is not listed in the Orphaned comments box: the thread is anchored on its block.
- **Set target** (answer 13): while the popover of a thread is open, and the thread is either a
  thread whose target is not found or a whole-block thread whose markers hold at least one code
  block, a non-collapsed selection whose two ends are inside the content of one code block between
  that thread's markers turns the Comment button into "Set target" (same place, same
  Cmd/Ctrl+Alt+M shortcut). Choosing it posts `previewCommentRetarget` with the block's rank among
  the code blocks between the thread's markers, the positions and the text, exactly as a create
  does. A selection in a code block outside the thread's markers offers the Comment button as
  usual, never "Set target". A thread with a found target is changed by dragging its grips, not by
  "Set target". "Set target" is not offered with `preview.showComments` off, in a read-only preview,
  in an open block editor, or for a thread whose block is not valid.

### Host (`src/session/features/comments.ts`, `documentComments.ts`)

- The create message carries the code target; `src/core/protocol/pageToHost.ts` validates it
  (positions, rank, bounded text, `MAX_BODY_LENGTH` for the text) and drops a malformed one, as for
  the other comment messages (`REVIEW-069`).
- Create writes the block markers around the top-level block that holds the code block (today's
  widening), the thread block with its `<target>` and the first message, in one edit list, one undo
  step, through the existing path. Before writing, the host checks that the text at the sent
  positions in that code block of the open buffer equals the sent text; otherwise it refuses with
  CR-543's "The document changed meanwhile. Try again."
- The new page-to-host message `previewCommentRetarget` (thread ID, new target) replaces the
  `<target>` element of that thread block, one undo step, same text check and refusals as Reply,
  refused for a thread block that is not valid with "Fix the thread block in the Markdown source
  first.", refused with `preview.showComments` off with CR-543's text. For a whole-block thread
  ("Set target", answer 13) it inserts the `<target>` element after the thread block's header line,
  before its first `<comment>`, one undo step; the rank must name a code block between that
  thread's markers, otherwise the message is refused with "The document changed meanwhile. Try
  again.".
- Reply, Resolve, Reopen and Delete are unchanged; Delete removes the target with its block.
- `previewComments` carries, per thread, its target (`kind`, the resolved range in the block's text
  when found) and `targetNotFound` when not found.

### Render (`src/core/render/`)

- Nothing changes in the rendered HTML of the document: the markers and the thread block render as
  today, and the code block renders as today. The highlight and its grips are added by the page.

## Out of scope

- Targets in images (frames) and diagrams: the two following change requests (answer 4).
- Comments inside math, a `{literalinclude}`, an inline code span (already handled by CR-543's
  "just outside the construct" rule), or the code shown by a diagram's source.
- Rewriting the stored position when the passage is found elsewhere (only a drag changes it).
- Several passages in one thread.
- A selection over a code block and text around it: unchanged.
- Showing the target in VS Code's text editor (decorations, Problems panel).
- A Move target button (answer 10 chose dragging).

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change") first.

- Approved StRS altered, with the owner's agreement (answer 8): `StRS-MDOKFSTUDIO-REVIEW-003`,
  "Rationale and constraints". Before: "Selections in code, diagrams, math, the properties table and
  open editors offer no comment." After: "Selections in diagrams, math, the properties table and
  open editors offer no comment; a selection inside one code block comments on that exact passage,
  the code left unchanged." `approved_by` and `approved_at` are set as the rule "Approved
  requirements" says, the PR body lists it under "Approved requirements changed", and the owner's
  review is requested.
- SwRS to update, markers moved with the code: `REVIEW-038` (Comment button over code), `-049` (the
  passage sent), `-069` (validation of the create message), `-225` (the `<target>` element in the
  format), `-226` (code blocks: markers around the whole block, target inside), `-227` (target
  states), `-228` (the retarget edit, one undo step), `-021` (a code highlight opens the popover),
  `-230` (retarget refused with the setting off); every SwRS whose `@implements_req` sits in a
  touched function is checked.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations): the code target format
  and its validation; finding the target again (at its position, nearest occurrence, not found, never
  outside its block); the highlight of the exact characters without changing the code's text;
  dragging an end of the highlight retargets the thread; "Set target" on a not-found or whole-block
  thread; "Target not found" on the badge and in the
  popover, not in the Orphaned comments box.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, skill, glossary, changelog

- `docs/user/review-comments.md`: commenting a passage of code, the `<target>` element with the
  example above, how the passage is found again, "Target not found", dragging the ends of the
  highlight, "Set target".
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row of
  `SKILL.md` and an example in `references/examples.md` with a code target, rendered by the skill
  test (markers hidden, thread block not a chip, code unchanged).
- `.agents/glossary/common.md`: new terms "Target" (the precise part of a block a thread is about,
  stored in its thread block), "Target not found", "Target grip" (the handle at each end of a
  target's highlight) and "Set target" (the popover action that gives a thread a new target from a
  selection).
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> code-comments`) and the PR.

## Evidence

Every check reads the shipped files at the head under test (`references/examples.md`,
`docs/user/review-comments.md`), never a copy. A prepared text is used only for a broken input (a
`<target>` that cannot be read, a target text found twice), named as such.

- **Format** (`test/core/comments/`): serialize and read round trip of a thread block with a target;
  a target text holding `-->`, `</comment>`, `</target>`, `&amp;`, tabs, CRLF and characters outside
  the BMP (an emoji counts one column) comes back exactly; each unreadable `<target>` form makes the
  block not valid; a block without `<target>` reads as a whole-block thread.
- **Finding again** (core): found at `start`; found once elsewhere after lines were inserted above;
  found twice, none at `start`: the nearer one is used, on each side of the stored position; two
  at the same distance: the one after is used; not
  found when deleted and when the rank names no code block; the same text in another code block is
  never used; `block="2"` in an admonition holding two code blocks.
- **Edit plans** (core): create writes block markers around the code block (or its top-level
  container), the code bytes unchanged; retarget changes only the `<target>` lines; the rest of the
  document byte for byte the same; "Set target" on a whole-block thread inserts only the `<target>`
  lines; line ending kept.
- **Render invariance**: the document rendered with the thread equals the document rendered without
  it, marker elements removed, for a fenced block, a tilde fence, an indented block, a
  `{code-block}` directive, a code block in a list item and in an admonition.
- **Page** (`test/page/modules/`): a selection inside a code block shows the Comment button and
  posts the passage positions; a selection in a mermaid fence does not; the highlight covers exactly
  the target characters across two token spans and two lines, and the block's `textContent` is
  unchanged; dragging the end grip one line down posts the new positions and text; dragging the start
  past the end swaps them; Escape cancels with no message; a grip dragged outside the block stops at
  its edge; no grip with the setting off or in a read-only preview; a not-found thread shows the badge
  and the mention, not an Orphaned entry; with a not-found thread's popover open, a selection in its
  code block shows "Set target" and posts the retarget, and the same for a whole-block thread on a
  code block; a selection in a code block outside the thread's markers shows Comment, not "Set
  target"; no "Set target" for a found target, with the setting off or in a read-only preview.
- **Host** (`test/session/`, `src/host-memory/`): create, retarget (replacing a target and
  inserting one into a whole-block thread) and their refusals (changed text, a rank naming no code
  block between the markers, open edit, read-only file, setting off, block not valid) with their
  texts, one undo step each.
- **Real VS Code** (`test/integration/`): select a passage in a code block, Comment, save: the file
  holds the markers around the block, the target and the code unchanged; edit a line above in the
  text editor, the highlight follows; drag the end grip, the file's `<target>` changes and one undo
  restores it; delete the passage, the badge and the mention show; open its popover, select a
  passage, "Set target": the file's `<target>` changes and the highlight returns. These run in CI only on `main` or
  a dispatch: `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` gains a code-target thread (with its grips
  shown) and a not-found one; the visual jobs run because `src/page/` changes.
- **Performance**: `REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update`, the writing skill test, and `just preflight`.

## Questions for the Chief of Staff

None: answers 13 and 14 settled the two questions of the previous draft.
