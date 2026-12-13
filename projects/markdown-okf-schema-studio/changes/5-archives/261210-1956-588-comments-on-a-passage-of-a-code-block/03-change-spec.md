# Comment an exact passage inside a code block

Short name: `code-comments`. Repository: `markdown-okf-schema-studio`, base `origin/main`.
Destination: batch-14 (answer 7). First of three change requests: this one sets the target format
that `comments-on-frames-of-an-image` and `comments-on-an-element-of-a-diagram` reuse (answer 4).
It is part (1) of the split of answer 20; `move-a-code-comment-target` (part 2: the grips and
"Set target") stacks on it (answer 23).

## Goal

Today a review comment cannot be started inside a code block: the Comment button is absent over
code, and a selection that reaches a code block widens to the whole block, shown with a badge. The
reviewer cannot say "this argument, on line 3", only "this block".

After this change a reviewer selects any passage inside a code block, to the character, and
comments on it. The code is never altered: the thread's two markers stay around the whole block,
as today, and the thread block carries a target that names the exact passage (answers 1 and 5). The
preview highlights exactly that passage inside the code. When the code moves, the highlight follows
the passage; when the passage can no longer be found, the thread stays on the whole block with a
"Target not found" mention on the badge and in the popover (answers 6 and 12). Moving, resizing or
setting a target is the next change request.

## Decisions of the grill (02-answers.md)

1. Q1, code: the commented content is not altered. The thread sits on the whole block (markers
   around it) and metadata in the thread points at the precise passage.
2. Q2, diagram: same principle, the target found by id, text or position. Not in this change
   (answer 4); it binds the format only in that the format must leave room for it (`kind`).
3. Q3, image: same principle, one or several frames. Not in this change (answer 4); same remark.
4. Q4: three change requests, code first, then image, then diagram. This one defines the target
   format; the two others add their own target kinds to it.
5. Q5: the code target is the exact passage, to the character.
6. Q6: a target that can no longer be found leaves the thread on the whole block with a "target not
   found" mention. The second half, "the user can move or resize the target afterwards", is
   delivered by `move-a-code-comment-target` (answer 23).
7. Q7: the three change requests join batch-14.
8. code-comments-Q1: the owner approves the new text of `StRS-MDOKFSTUDIO-REVIEW-003` as written
   under "Requirements".
9. code-comments-Q2: a Studio version older than this change shows such a thread as orphaned
   ("not valid"), never rewritten; acceptable.
10. code-comments-Q3 (dragging the ends of the highlight): `move-a-code-comment-target`, not here
    (answer 23).
11. code-comments-Q4: when the passage is not at the stored position but occurs in the block, the
    occurrence nearest to the stored position is the target, not "not found".
12. code-comments-Q5: "Target not found" shows as the badge on the block and a line in the popover;
    the thread is not listed in the Orphaned comments box.
13. code-comments-Q6 ("Set target"): `move-a-code-comment-target`, not here (answer 23).
14. Settled by the Chief of Staff: two occurrences at an equal distance from the stored position,
    the one after is taken.
15. code-comments-Q7 ("Set target" survives the popover): `move-a-code-comment-target`, not here.
16. code-comments-Q8, code inside a container: when found, only the target is highlighted, never the
    container's text; when not found, the badge sits on the code block named by `block`, not on the
    container. Its "Set target" half goes to `move-a-code-comment-target`.
17. code-comments-Q9, review skill: `comment.py list` shows the target (text and position) with the
    passage, `skills/review/SKILL.md` describes `<target>`, `SwRS-MDOKFSTUDIO-REVIEW-233` is
    updated and a test replies into a thread with a target.
18. code-comments-Q10, over 10 000 characters: a selection in a code block longer than 10 000
    characters offers no Comment button. (Its "Set target" and grip halves go to
    `move-a-code-comment-target`.)
19. code-comments-Q11, adding "or moves its target" to the normative sentence of
    `StRS-MDOKFSTUDIO-REVIEW-003`: it describes moving, so it is written by
    `move-a-code-comment-target`, whose request names "the StRS-MDOKFSTUDIO-REVIEW-003 change"
    (see the question at the end).
20. code-comments-Q12: two change requests stacked in batch-14; this one is the format, creation,
    finding again, the highlight and "Target not found".
21. Settled by the Chief of Staff: the `block` rank counts only the blocks that can take a code
    target: fenced code (backtick or tilde), indented code and the code directives of answer 26;
    never diagram fences, math or `{literalinclude}`.
22. Settled by the Chief of Staff: the page has no read-only state, so no page test of one; the host
    refuses a write to a read-only file as today.
23. Scope: part (1) of answer 20 only. Moving or setting a target is removed from this
    specification.
24. Settled by the Chief of Staff: the "or moves its target" sentence of answer 19 belongs to
    `move-a-code-comment-target`, not here.
25. Settled by the Chief of Staff: included content and raw HTML `<pre><code>` offer no Comment
    button, as today (`SKIP`, `SwRS-MDOKFSTUDIO-REVIEW-038`).
26. Settled by the Chief of Staff: every directive the preview renders as a highlighted code block
    from the document's own source takes a code target and counts in the `block` rank. Checked in
    the code: `{code}`, `{code-block}` and `{sourcecode}` (one directive of `myst-directives`, its
    two aliases) and `{code-cell}` (its input; the output placeholder is not code) all render as a
    `code` node, highlighted with `.myst-code-line` spans (`test/core/render/mystFeatures.test.ts`).
27. Settled by the Chief of Staff: the 10 000 limit of answer 18 is on the selected passage, not on
    the block, in the unit `MAX_BODY_LENGTH` uses today: the JavaScript string length, that is
    UTF-16 code units.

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
- **`block`**: the 1-based rank, in source order, of the code block among the blocks between the
  thread's two markers that can take a code target: fenced code (backtick or tilde), indented code,
  `{code}`, `{code-block}`, `{sourcecode}` and `{code-cell}` (answers 21 and 26). Diagram fences,
  math and `{literalinclude}` are not counted. It is
  `1` when the markers wrap one code block; it matters when the markers widen to a top-level
  container (an admonition, a list, a quote) that holds several code blocks.
- **`start`** and **`end`**: `line:column` of the first and of the last selected character, both
  included, 1-based, counted in the block's content as the preview shows it: the lines between the
  fences (or of an indented block, or of a code directive's body), without the container's indentation
  or `>` prefixes and without the fence and option lines. A column counts Unicode code points, so
  an agent counting characters gets the same number as the Studio. A target spans one or several
  lines; a line break inside it is part of the passage.
- **Body**: the exact selected text, escaped as a message body (`&amp;`, `&lt;`, `&gt;`), lines
  joined by the document's line ending. It is what finds the passage again. Its unescaped text has a
  length of 1 to 10 000 in the unit of `MAX_BODY_LENGTH` (`src/core/comments/commentModel.ts`): the
  JavaScript string length, UTF-16 code units (answer 27). Columns count code points; the limit
  counts code units, as every comment body does today.
- **At most one** `<target>` per thread for kind `code` (answer 5: "the exact passage"). A thread
  block with no `<target>` is a whole-block thread, as today.
- **Several threads on one code block** (answer 1, "le ou les thread"): each thread has its own pair
  of block markers around the block and its own thread block and target, written by the existing
  `planCreate` placement (`blockOffset` already steps over the thread blocks and end markers that
  follow).
- Serialization lives beside `serializeThreadBlock` in `src/core/comments/inFileFormat.ts`; reading
  beside `readThreadBlock` in `src/core/comments/inFileThreads.ts`. A `<target>` that cannot be read
  (unknown attribute, `block` below 1, a position that is not `line:column`, `end` before `start`, an
  empty or over-long body, a second `<target>`, a `<target>` after a `<comment>`) makes the thread
  block "not valid", as an unreadable `<comment>` does today, so it is never rewritten
  (`FIX_THREAD_BLOCK`).
- The repair and move paths of CR-543 (`inFileRepair.ts`, `inFileMove.ts`) keep a `<target>` byte for
  byte when they rewrite or move a thread block.

## Finding the target again

On every read of the document (the debounced path of `src/session/features/comments.ts`), for an
anchored thread with a code target, the host resolves the target in the code block named by `block`
and gives the thread one of two target states:

- **found**:
  - the target text is in that block at `start`; or
  - it is not there but occurs elsewhere in that block: the occurrence nearest to the stored
    position is used (answer 11). Distance is the number of code points between the stored `start`
    and the occurrence's first character in the block's text. Two occurrences at the same distance,
    one before and one after the stored position: the one after is used (answer 14).
- **not found**: the block named by `block` is missing or is no longer a code block, or the text
  does not occur in that block.

The search stays inside the thread's own code block: a target is never looked for in another block.
The stored target is never rewritten by a read. A thread whose markers are broken stays orphaned
with its reason as today; its target is not resolved.

## What the reviewer sees and does

### Page (`src/page/modules/`)

- `commentCompose.ts`: a non-collapsed selection whose two ends are inside the content of the same
  code block (`pre > code`, its `.myst-code-line` spans of `src/core/render/highlight.ts`) offers the
  Comment button and Cmd/Ctrl+Alt+M. The page sends the block's rank (answer 21) and the selected
  passage as `line:column` positions in the block's text, with the text itself. Positions are read
  from the text of the `code` element, with or without `.myst-code-line` spans: a block of two lines
  or more, or with a known language, has one span per line carrying its text and its newline
  (`wrapCodeLines` of `highlight.ts`); a one-line block of an unknown language keeps its plain text
  and has none. Either way the text of the `code` element is the block's source text. Line numbers
  and the filename label are not part of the text. A selection that starts or ends outside the code
  block behaves as today.
- A selected passage in a code block longer than 10 000 (UTF-16 code units, answer 27) offers no
  Comment button and no shortcut action, whatever the block's own length (answer 18).
- Not offered: in a diagram fence (`mermaid`, PlantUML, Vega and the other diagram figures, the
  diagram change request), in math, in `{literalinclude}` output (its text is in another file), in
  included content and raw HTML `<pre><code>` (answer 25: `SKIP`, `REVIEW-038`), in an open block
  editor, with `preview.showComments` off. These keep today's behaviour. The page has no read-only
  state (answer 22): a create on a read-only file is refused by the host as today.
- `commentPlan.ts` and `commentPlacements.ts`: a thread with a found target highlights exactly the
  target's characters inside the code, across token spans and lines, without changing the code's
  text content (copy button, find, Copy as Markdown read the same text). In a container, only the
  target is highlighted, never the container's text (answer 16). The highlight opens the popover
  like any other highlight (`REVIEW-021`). Code is otherwise still skipped (`SKIP`) for text
  threads.
- A thread with a target not found shows today's badge, on the code block named by `block` (not on
  its container, answer 16; on the whole block when that code block is missing); its popover shows
  the line "Target not found: the commented passage is no longer in this code block." above the
  messages (answer 12). It is not listed in the Orphaned comments box: the thread is anchored on its
  block.
- Overlaps in batch-14: CR-586 (`comment-highlight-exact-placement`) changes
  `src/core/comments/inFilePlacement.ts`, `docs/user/review-comments.md`, the writing skill's
  `references/examples.md` and `SwRS-MDOKFSTUDIO-REVIEW-226`; it may also touch the page modules
  above. CR-587 changes `skills/review/SKILL.md` and `test/build/test_review_skill.py`. Whichever
  merges first, this change rebases on it.

### Host (`src/session/features/comments.ts`, `documentComments.ts`)

- The create message carries the code target; `src/core/protocol/pageToHost.ts` validates it
  (positions, rank, text of length 1 to 10 000 by `MAX_BODY_LENGTH`) and drops a malformed one, as
  for the other comment messages (`REVIEW-054`; `REVIEW-069` is deprecated).
- Create writes the block markers around the top-level block that holds the code block (today's
  widening), the thread block with its `<target>` and the first message, in one edit list, one undo
  step, through the existing path. Before writing, the host checks that the text at the sent
  positions in that code block of the open buffer equals the sent text; otherwise it refuses with
  CR-543's "The document changed meanwhile. Try again." The other refusals (open edit, read-only
  file, setting off) and their texts are today's.
- Reply, Resolve, Reopen and Delete are unchanged and keep the `<target>`; Delete removes it with its
  block.
- `previewComments` carries, per thread, its target (`kind`, the resolved range in the block's text
  when found) and `targetNotFound` when not found.

### Render (`src/core/render/`)

- Nothing changes in the rendered HTML of the document: the markers and the thread block render as
  today, and the code block renders as today. The highlight is added by the page.

### Review skill (`skills/review/`, answer 17)

- `scripts/comment.py`: `parse_messages` skips the `<target>` element (it is not a message);
  `list` shows, for a thread with a target, the target's text (first 200 characters, unescaped) and
  its `block`, `start` and `end`, after the passage, in the text output and in `--json`; `reply`
  inserts the reply before the closing `-->` and leaves the `<target>` byte for byte.
- `SKILL.md`: the format section describes `<target>` (what it points at, that it is not a message,
  never written or edited by the agent).

## Out of scope

- Moving or resizing a target (grips), "Set target", and the "or moves its target" sentence of
  `StRS-MDOKFSTUDIO-REVIEW-003`: `move-a-code-comment-target` (answers 19 and 23).
- Targets in images (frames) and diagrams: the two following change requests (answer 4).
- Comments inside math, a `{literalinclude}`, an inline code span (already handled by CR-543's
  "just outside the construct" rule), or the code shown by a diagram's source.
- Rewriting the stored position when the passage is found elsewhere.
- Several passages in one thread.
- A selection over a code block and text around it: unchanged.
- Showing the target in VS Code's text editor (decorations, Problems panel).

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
- SwRS to update, markers moved with the code: `REVIEW-038` (Comment button over code, not over
  10 000 in the passage; included content and raw HTML code still none), `-049` (the passage and
  target sent), `-054` (validation of the create message; not the deprecated `-069`), `-225` (the `<target>` element read), `-226` (code blocks: markers around the whole
  block, target inside, code unchanged), `-227` (target states posted), `-228` (create with a target,
  one undo step), `-021` (a code highlight opens the popover), `-233` (the comment CLI lists the
  target and keeps it on reply, answer 17); every SwRS whose `@implements_req` sits in a touched
  function is checked.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations): the code target format
  and its validation; finding the target again (at its position, nearest occurrence, tie after, not
  found, never outside its block, the rank counting only code-target blocks); the highlight of the
  exact characters, container text excluded, without changing the code's text; "Target not found"
  on the badge of the named code block and in the popover, not in the Orphaned comments box.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, skill, glossary, changelog

- `docs/user/review-comments.md`: commenting a passage of code, the `<target>` element with the
  example above, how the passage is found again, "Target not found".
- Writing skill `skills/writing-for-markdown-okf-schema-studio/` (constitution 6): the Review row of
  `SKILL.md` and an example in `references/examples.md` with a code target, rendered by the skill
  test (markers hidden, thread block not a chip, code unchanged).
- Review skill: see "Review skill" above.
- `.agents/glossary/common.md`: new terms "Comment target" (the precise part of a block a thread is
  about, stored as `<target>` in its thread block) and "Comment target not found" (the state of a
  thread whose target is no longer in its block). The UI text stays "Target not found".
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> code-comments`) and the PR.

## Evidence

Every check reads the shipped files at the head under test (`references/examples.md`,
`docs/user/review-comments.md`, `skills/review/scripts/comment.py`), never a copy. A prepared text is
used only for a broken input (a `<target>` that cannot be read, a target text found twice), named as
such.

- **Format** (`test/core/comments/`): serialize and read round trip of a thread block with a target;
  a target text holding `-->`, `</comment>`, `</target>`, `&amp;`, tabs, CRLF and characters outside
  the BMP (an emoji counts one column) comes back exactly; each unreadable `<target>` form makes the
  block not valid; a block without `<target>` reads as a whole-block thread; repair and move keep the
  `<target>` byte for byte.
- **Finding again** (core): found at `start`; found once elsewhere after lines were inserted above;
  found twice, none at `start`: the nearer one is used, on each side of the stored position; two at
  the same distance: the one after is used; not found when deleted and when the rank names no code
  block; the same text in another code block is never used; `block="2"` in an admonition holding two
  code blocks; a mermaid fence, a math block and a `{literalinclude}` between the markers are not
  counted by the rank, and a `{code}`, a `{sourcecode}` and a `{code-cell}` are.
- **Shipped examples**: a check reads the `<target>` example of each of the two shipped files,
  `docs/user/review-comments.md` and the writing skill's `references/examples.md`, at the head under
  test, and asserts that its thread block is valid and its target found at its `start`.
- **Edit plans** (core): create writes block markers around the code block (or its top-level
  container) and the thread block with its target, the code bytes unchanged, the rest of the
  document byte for byte the same, line ending kept.
- **Render invariance**: the document rendered with the thread equals the document rendered without
  it, marker elements removed, for a fenced block, a tilde fence, an indented block, a
  `{code-block}`, a `{code}`, a `{sourcecode}` and a `{code-cell}` directive, a code block in a list
  item and in an admonition.
- **Page** (`test/page/modules/`): a selection inside a code block shows the Comment button and
  posts the rank, positions and text, in a multi-line highlighted block and in a one-line block of
  an unknown language (no `.myst-code-line` span); a selection in a mermaid fence, in included
  content and in a raw HTML `<pre><code>` does not; a selected passage over 10 000 code units does
  not, and one of 10 000 in a longer block does; the highlight covers exactly the target characters
  across two token spans and two lines, and the block's `textContent` is unchanged; in an admonition,
  only the target is highlighted; a not-found thread shows the badge on its code block and the
  mention in the popover, not an Orphaned entry.
- **Host** (`test/session/`, `src/host-memory/`): create with a target and its refusals (changed
  text, a rank naming no code block, open edit, read-only file, setting off) with their texts, one
  undo step; Reply, Resolve and Delete on a thread with a target.
- **Review skill** (`test/build/test_review_skill.py`, `test/core/comments/reviewSkillReply.test.ts`):
  `comment.py list` (text and `--json`) shows the target; `comment.py reply` into a thread with a
  target lands the reply, keeps the `<target>`, and Studio reads the thread with the target found.
- **Real VS Code** (`test/integration/`): select a passage in a code block, Comment, save: the file
  holds the markers around the block, the target and the code unchanged; edit a line above in the
  text editor, the highlight follows; delete the passage, the badge and the mention show. These run
  in CI only on `main` or a dispatch: `gh workflow run ci.yml --ref <branch> -f heavy=true` before
  the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` gains a code-target thread and a not-found
  one; the visual jobs run because `src/page/` changes.
- **Performance**: `REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update`, the writing skill test, and `just preflight`.

## Questions for the Chief of Staff

None. Settled: answer 19 (`StRS-MDOKFSTUDIO-REVIEW-003`) lands in `move-a-code-comment-target`.
