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
preview highlights exactly that passage inside the code. When the code changes so that the passage
can no longer be found, the thread stays on the whole block with a "target not found" mention, and
the reviewer can set a new target afterwards (answer 6).

## Decisions of the grill (02-answers.md)

1. Q1, code: the commented content is not altered. The thread sits on the whole block (markers
   around it) and metadata in the thread points at the precise passage.
2. Q2, diagram: same principle, the target found again by id, text or position. Not in this change
   (answer 4); it binds the format only in that the format must leave room for it.
3. Q3, image: same principle, one or several frames. Not in this change (answer 4); same remark.
4. Q4: three change requests, code first, then image, then diagram. This one defines the target
   format; the two others add their own target kinds to it.
5. Q5: the code target is the exact passage, to the character.
6. Q6: a target that can no longer be found leaves the thread on the whole block with a "target not
   found" mention; the user can move or resize the target afterwards.
7. Q7: the three change requests join batch-14.

What CR-543 (`comment-threads-in-file`) settled still holds unless this specification says
otherwise: the `COMMENT` format, the states and orphan reasons, the writes through the editor buffer
as one undo step, the refusals and their texts, `preview.showComments`, and the rule that nothing is
ever re-attached by a guess.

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

- **`kind`**: `code`. The image and diagram change requests add their own kinds; a kind this
  version does not know makes the thread block "not valid" (see Question 2 on old versions).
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

- **found**: the target text is in that block at `start`, or, when it is not there, the text
  occurs exactly once in that block (the code moved; the found place is used, the stored position is
  not rewritten).
- **not found**: the block named by `block` is missing or is no longer a code block, the text is not
  in the block, or it occurs several times and none at `start` (nothing is guessed, CR-543's rule).

The stored target is never rewritten by a read; only an action of the reviewer changes it (create,
Move target). A thread whose markers are broken stays orphaned with its reason as today; its target
is not resolved.

## What the reviewer sees and does

### Page (`src/page/modules/`)

- `commentCompose.ts`: a non-collapsed selection whose two ends are inside the content of the same
  code block (`pre > code`, its `.myst-code-line` spans of `src/core/render/highlight.ts`) offers the
  Comment button and Cmd/Ctrl+Alt+M. The page sends the block's source lines and the selected
  passage as `line:column` positions in the block's text (each `.myst-code-line` carries its text and
  its newline, so the text of the block is its source text). Line numbers and the filename label are
  not part of the text. A selection that starts or ends outside the code block behaves as today.
- Not offered: in a diagram fence (`mermaid`, PlantUML, Vega and the other diagram figures, the
  diagram change request), in math, in `{literalinclude}` output (its text is in another file), in an
  open block editor, with `preview.showComments` off, in a read-only preview. These keep today's
  behaviour.
- `commentPlan.ts` and `commentPlacements.ts`: a thread with a found target highlights exactly the
  target's characters inside the code, across token spans and lines, without changing the code's
  text content (copy button, find, Copy as Markdown read the same text). The highlight opens the
  popover like any other highlight. Code is otherwise still skipped (`SKIP`) for text threads.
- A thread with a target not found shows today's badge on the block; its popover shows the line
  "Target not found: the commented passage is no longer in this code block." above the messages.
  It is not listed in the Orphaned comments box: the thread is anchored on its block.
- `commentThreads.ts`: the popover of a code-target thread (found or not) and of a whole-block thread
  on a code block offers **Move target** (proposed, see Question 3): the reviewer selects a new
  passage in the same code block, then presses Move target; the host rewrites the `<target>` element
  only, as one undo step. This is how the reviewer moves or resizes the target (answer 6). Without a
  selection in that block the button says "Select the new passage in this code block first."

### Host (`src/session/features/comments.ts`, `documentComments.ts`)

- The create message carries the code target; `src/core/protocol/pageToHost.ts` validates it
  (positions, rank, bounded text, `MAX_BODY_LENGTH` for the text) and drops a malformed one, as for
  the other comment messages (`REVIEW-069`).
- Create writes the block markers around the top-level block that holds the code block (today's
  widening), the thread block with its `<target>` and the first message, in one edit list, one undo
  step, through the existing path. Before writing, the host checks that the text at the sent
  positions in that code block of the open buffer equals the sent text; otherwise it refuses with
  CR-543's "The document changed meanwhile. Try again."
- The new action `previewCommentRetarget` (thread ID, new target) replaces the `<target>` element of
  that thread block (or inserts it in a whole-block thread), same checks and refusals as Reply,
  refused for a thread block that is not valid with "Fix the thread block in the Markdown source
  first.", refused with `preview.showComments` off with CR-543's text.
- Reply, Resolve, Reopen and Delete are unchanged; Delete removes the target with its block.
- `previewComments` carries, per thread, its target (`kind`, the resolved range in the block's text
  when found) and `targetNotFound` when not found.

### Render (`src/core/render/`)

- Nothing changes in the rendered HTML of the document: the markers and the thread block render as
  today, and the code block renders as today. The highlight is added by the page.

## Out of scope

- Targets in images (frames) and diagrams: the two following change requests (answer 4).
- Comments inside math, a `{literalinclude}`, an inline code span (already handled by CR-543's
  "just outside the construct" rule), or the code shown by a diagram's source.
- Rewriting the stored position when the passage is found elsewhere (only Move target changes it).
- Several passages in one thread.
- A selection over a code block and text around it: unchanged.
- Showing the target in VS Code's text editor (decorations, Problems panel).

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change") first.

- Approved StRS altered: `StRS-MDOKFSTUDIO-REVIEW-003`, whose "Rationale and constraints" says
  "Selections in code, diagrams, math, the properties table and open editors offer no comment".
  After: "Selections in diagrams, math, the properties table and open editors offer no comment; a
  selection inside one code block comments on that exact passage, the code left unchanged." This
  needs the owner's agreement (Question 1) before the PR; with it, `approved_by` and `approved_at`
  are set as the rule "Approved requirements" says, the PR body lists it under "Approved
  requirements changed", and the owner's review is requested.
- SwRS to update, markers moved with the code: `REVIEW-038` (Comment button over code), `-049` (the
  passage sent), `-069` (validation of the create message), `-225` (the `<target>` element in the
  format), `-226` (code blocks: markers around the whole block, target inside), `-227` (target
  states), `-228` (the retarget action), `-021` (a code highlight opens the popover), `-230`
  (retarget refused with the setting off); every SwRS whose `@implements_req` sits in a touched
  function is checked.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations): the code target format
  and its validation; finding the target again (found, not found, nothing guessed); the highlight of
  the exact characters without changing the code's text; Move target.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, skill, glossary, changelog

- `docs/user/review-comments.md`: commenting a passage of code, the `<target>` element with the
  example above, "Target not found" and Move target.
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row of
  `SKILL.md` and an example in `references/examples.md` with a code target, rendered by the skill
  test (markers hidden, thread block not a chip, code unchanged).
- `.agents/glossary/common.md`: new terms "Target" (the precise part of a block a thread is about,
  stored in its thread block) and "Target not found".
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
  not found when deleted, when found twice and none at `start`, when the rank names no code block;
  `block="2"` in an admonition holding two code blocks.
- **Edit plans** (core): create writes block markers around the code block (or its top-level
  container), the code bytes unchanged; retarget changes only the `<target>` lines; the rest of the
  document byte for byte the same; line ending kept.
- **Render invariance**: the document rendered with the thread equals the document rendered without
  it, marker elements removed, for a fenced block, a tilde fence, an indented block, a
  `{code-block}` directive, a code block in a list item and in an admonition.
- **Page** (`test/page/modules/`): a selection inside a code block shows the Comment button and
  posts the passage positions; a selection in a mermaid fence does not; the highlight covers exactly
  the target characters across two token spans and two lines, and the block's `textContent` is
  unchanged; a not-found thread shows the badge and the mention, not an Orphaned entry; Move target
  posts the new positions.
- **Host** (`test/session/`, `src/host-memory/`): create, retarget and their refusals (changed
  text, open edit, read-only file, setting off, block not valid) with their texts, one undo step
  each.
- **Real VS Code** (`test/integration/`): select a passage in a code block, Comment, save: the file
  holds the markers around the block, the target and the code unchanged; edit a line above in the
  text editor, the highlight follows; delete the passage, the badge and the mention show; Move target
  on a new selection brings the highlight back. These run in CI only on `main` or a dispatch:
  `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` gains a code-target thread and a
  not-found one; the visual jobs run because `src/page/` changes.
- **Performance**: `REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update`, the writing skill test, and `just preflight`.

## Questions for the Chief of Staff

1. **Approved StRS.** `StRS-MDOKFSTUDIO-REVIEW-003` (approved, owner `gaetan@xeberon.net`) says
   selections in code offer no comment. May the change alter that constraint as written under
   "Requirements"? It needs the owner's agreement on the before/after text.
2. **Target format.** Confirm the `<target kind="code" block start end>` element with the passage as
   its body, inclusive 1-based `line:column` positions counted in code points, and one target per
   code thread. A Studio version before this change reads such a thread block as "not valid" (shown
   orphaned, never rewritten): acceptable, or must older versions ignore the element?
3. **Moving or resizing the target (answer 6).** The answers say the user can move or resize the
   target but not how. Proposed: a Move target button in the thread popover that takes the current
   selection in the same code block. Confirm, or name the gesture (for example dragging the
   highlight's ends).
4. **Finding the target again.** Proposed: at its position, else its text once in the block; a text
   found several times and none at its position is "not found". Confirm, or prefer the occurrence
   nearest to the stored position.
5. **"Target not found" place.** Proposed: the badge on the block and a line in the popover, not an
   entry of the Orphaned comments box. Confirm.
