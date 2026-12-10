# Move or set the target of a comment on a code block

Short name: `code-comments` (retarget part). Repository: `markdown-okf-schema-studio`, base: the
branch of `comments-on-a-passage-of-a-code-block`, stacked on it in batch-14 (answers 20 and 23).
This change request is part (2) of the split of answer 20: it needs the `<target>` format, the
finding again, the highlight and "Target not found" that part (1) delivers, and changes none of
them.

## Goal

After part (1), a reviewer can comment an exact passage of a code block, and a thread whose passage
can no longer be found stays on the whole block with "Target not found". But nobody can say "no,
this argument, not that one": the target is fixed for life, and a lost target can only be
recreated by deleting the thread and losing its discussion.

After this change the reviewer:

- **drags the ends of the highlight** of a found target to move or resize it, to the character,
  inside the same code block (answer 10, "Tirer les bords");
- **uses "Set target"**: with the thread popover open, selects a passage in the code block and
  presses "Set target", for a thread whose target is not found or a thread on the whole code block
  (answer 13).

Either way the code is never altered: only the thread's `<target>` element is written, as one undo
step, and the markers stay around the whole block (answer 1).

## Decisions of the grill (02-answers.md)

1. visuals-Q1, code: the code is not altered; the thread sits on the whole block and its
   `<target>` points at the passage. A retarget writes only the `<target>`.
2. visuals-Q2, diagram, and visuals-Q3, image: not in this change; the grips and "Set target" of
   their targets belong to their own change requests.
3. visuals-Q4: the split code, image, diagram; this is part of the code one.
4. visuals-Q5: a moved or set target is still an exact passage, to the character.
5. visuals-Q6: the second half, "the user can move or resize the target afterwards", is what this
   change delivers: the grips for a found target, "Set target" for a lost one.
6. visuals-Q7: batch-14.
7. code-comments-Q1: the `StRS-MDOKFSTUDIO-REVIEW-003` rationale line approved there is written by
   part (1); this change does not touch it.
8. code-comments-Q2: a Studio version older than part (1) shows a thread with a target as orphaned,
   never rewritten. A retarget writes the same format, so nothing changes for older versions.
9. code-comments-Q3: moving and resizing are by dragging the ends of the highlight, not by a Move
   target button.
10. code-comments-Q4 and the Chief of Staff's tie rule (answer 14): unchanged; after a retarget the
    new stored `start` is the position used by the nearest-occurrence search.
11. code-comments-Q5: "Target not found" shows on the badge and in the popover (part 1). A
    successful "Set target" makes the thread found again: the badge and the line go, the highlight
    and its grips show.
12. code-comments-Q6: "Set target" is offered, with the thread popover open, when a passage is
    selected in the code block; it applies to a thread whose target is not found and to a thread on
    the whole code block. A thread with a found target is retargeted by its grips.
13. code-comments-Q7: a press outside closes the popover as today (`REVIEW-218`); "Set target" stays
    offered for the thread that was last open until the selection made in the block collapses.
14. code-comments-Q8, code inside a container: a found target's grips sit on the target only, never
    on the container's text; "Set target" is offered only for a thread whose two markers stand on
    their own lines (block markers, `WHOLE_BLOCKS` of `src/core/comments/inFilePlacement.ts`), never
    for a thread whose markers sit inside a line of text.
15. code-comments-Q9, review skill: delivered by part (1); a retarget changes nothing the skill
    reads (`comment.py` reads the `<target>` as part (1) defines it).
16. code-comments-Q10, over 10 000 characters: a selection in a code block longer than 10 000
    characters offers no "Set target"; a grip stops when the target reaches 10 000 characters.
17. code-comments-Q11, `StRS-MDOKFSTUDIO-REVIEW-003`: the owner approves adding "or moves its
    target" to its normative sentence, with a path step (answer 24: written here). See
    "Requirements".
18. code-comments-Q12: two change requests stacked in batch-14; this one is the grips and "Set
    target".
19. Settled by the Chief of Staff (answer 21): the `block` rank counts only fenced, tilde, indented
    code and `{code-block}`; a retarget writes the rank of the code block the new target is in,
    counted that way.
20. Settled by the Chief of Staff (answer 22): the page has no read-only state; grips and "Set
    target" are offered where Reply is offered, and a retarget of a read-only file is refused by the
    host as today. No page test of a read-only state.
21. Answer 23: only the retarget part; the format, creation, finding again, highlight and "Target
    not found" are part (1).

What CR-543 and part (1) settled still holds: writes through the editor buffer as one undo step,
the refusals and their texts, `preview.showComments`, and a target never looked for outside its
thread's own code block by a read.

## What the reviewer sees and does

### Grips (`src/page/modules/`)

- A thread with a found code target shows a grip at each end of its highlight: one before the
  first character, one after the last, inside the code (`commentPlacements.ts`, beside the
  highlight part (1) adds). The grips are offered where the popover offers Reply (the writable
  hooks of `installCommentThreads` in `commentThreads.ts`), never while comments are hidden
  (toolbar Comments off or `preview.showComments` off, `REVIEW-230`).
- Dragging a grip moves that end to the character under the pointer, across token spans and lines,
  the highlight following live. The end stops:
  - at the first and last character of the code block's text (a target stays in its code block);
  - one character short of the other end (a target holds at least one character, as part (1)'s
    format requires);
  - when the target reaches 10 000 characters (answer 16).
- Line numbers and the filename label are never part of the target, as for creation in part (1).
- Releasing the grip sends the new target (rank, `start`, `end`, text) to the host. Until the host
  answers, the highlight stays at the new place; a refusal puts it back at the stored target and
  shows the reason as an alert, like a refused Resolve (`REVIEW-086`). Releasing where the drag
  started sends nothing. Escape during a drag cancels it and sends nothing.
- In a container (answer 14), the grips sit on the target only; the container's text takes none.
- Pressing a grip does not open or close the popover and does not start a text selection.

### Set target (`src/page/modules/commentCompose.ts`, `commentThreads.ts`)

- With the popover of a thread open, a non-collapsed selection whose two ends are in the text of
  one code block offers a "Set target" button beside the Comment button, when that thread:
  - has a code target that is not found, or has no target (a thread on the whole block); and
  - has its two markers on their own lines (answer 14); and
  - holds that code block between its markers.
- Pressing outside the popover to select closes it as today; "Set target" stays offered for the
  thread that was last open until the selection collapses (answer 13). Opening another thread's
  popover makes that thread the one "Set target" applies to.
- Not offered: a selection over 10 000 characters (answer 16), a selection that leaves the code
  block, a selection in a diagram fence, math or `{literalinclude}` output, a thread with a found
  target (its grips do it), with comments hidden.
- Pressing "Set target" sends the thread id and the target (rank, `start`, `end`, text) to the
  host; the button waits for the answer, a refusal shows its reason as an alert and changes
  nothing.

### Host (`src/session/features/comments.ts`, `documentComments.ts`, `src/core/comments/`)

- A new page message, `previewCommentRetarget`, carries the thread id and the code target; it is
  validated in `src/core/protocol/pageToHost.ts` like part (1)'s target of a create (rank at least
  1, `line:column` positions, `end` not before `start`, text of 1 to 10 000 characters) and a
  malformed one is dropped (`REVIEW-069`, `-074`). It is routed as a `comment` message in
  `src/session/pageMessages.ts` and handled whatever revision it names (`REVIEW-073`).
- The host writes, in one edit list, one undo step, through the existing path (`REVIEW-228`):
  - for a thread with a target, the new `<target>` element in place of the old one;
  - for a thread without one, a `<target>` inserted after the thread block's header line and
    before its first `<comment>`.
  The markers, the messages, the code and the rest of the document stay byte for byte the same.
  The pure planner sits in `src/core/comments/` beside part (1)'s target serialization.
- Before writing, the host checks that the text at the sent positions in the code block named by
  the rank, in the open buffer, equals the sent text, and that this code block is between the
  thread's markers; otherwise it refuses with "The document changed meanwhile. Try again."
  (`DOCUMENT_CHANGED`). A thread whose markers stand inside a line of text, or that is orphaned, is
  refused with the same text. The other refusals and their texts are today's: an open edit, a
  read-only file, review comments turned off (`REVIEW-230`), a thread block that is not valid
  (never rewritten, `FIX_THREAD_BLOCK`).
- After the write, the threads are posted again as today; the thread's target is found at its new
  place.

### Render (`src/core/render/`)

Nothing changes in the rendered HTML: the grips and the "Set target" button are added by the page.

## Out of scope

- Moving a thread to a code block outside its markers, or moving its markers.
- Grips or "Set target" for image frames and diagram elements: their change requests.
- Changing what part (1) delivers: the format, creation, the finding again, the highlight, "Target
  not found", the review skill.
- Retargeting a text thread (markers inside a line) or a thread of a `.comments.json` file.
- Removing a target to turn a thread back into a whole-block thread.
- Showing grips in VS Code's text editor.

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change", "Approved requirements") first.

- Approved StRS altered, with the owner's agreement (answer 17): `StRS-MDOKFSTUDIO-REVIEW-003`.
  - Normative sentence and `description`, before: "When a reviewer selects text in the preview and
    saves a comment, or replies to, resolves, reopens or deletes a thread, the Studio SHALL write
    …". After: "When a reviewer selects text in the preview and saves a comment, or replies to,
    resolves, reopens or deletes a thread, or moves its target, the Studio SHALL write …", the rest
    unchanged.
  - A path step in Path S2, after "The thread popover is open": the reader drags an end of the
    highlight of a code target, or selects a passage and presses Set target, and the host writes
    the new target into that thread block only (the new SwRS below), with its refusal option.
  - `approved_by` and `approved_at` are set as "Approved requirements" says, the PR body lists it
    under "Approved requirements changed", and the owner's review is requested.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations, deriving from
  `StRS-MDOKFSTUDIO-REVIEW-003`): the grips (where they show, the stops, live highlight, send on
  release, refusal puts back, Escape cancels); "Set target" (when offered, the thread it applies to
  surviving the popover, not offered over 10 000 characters or for a text thread); the
  `previewCommentRetarget` message and its validation; the host's retarget write (only the
  `<target>`, one undo step, its refusals).
- SwRS to update, markers moved with the code: `REVIEW-230` (no grip or "Set target" with comments
  turned off, the retarget refused), `-073` (the retarget message handled whatever revision),
  `-228` (a retarget is one undo step), the SwRS of part (1) on "Target not found" (gone after a
  successful "Set target"); every SwRS whose `@implements_req` sits in a touched function is
  checked.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, glossary, changelog

- `docs/user/review-comments.md`: moving or resizing a code target with the grips, and "Set
  target" for a lost target or a whole-block thread.
- Writing skill: unchanged, no rendered syntax changes (the `<target>` element is part (1)'s).
- `.agents/glossary/common.md`: new terms "Grip" (an end of a code target's highlight that can be
  dragged) and "Set target".
- `CHANGELOG.md` `## Unreleased`: one `feat` line ending with the CR reference
  (`CR-<number> code-comments`) and the PR.

## Evidence

Checks read the shipped files at the head under test (`docs/user/review-comments.md`,
`test/visual/fixtures/45-review-threads.md`), never a copy. A prepared text is used only for a
broken input (a thread block that is not valid), named as such.

- **Edit plan** (`test/core/comments/`): replacing a target and inserting one into a whole-block
  thread change only the `<target>` element; markers, messages, code, line endings and the rest of
  the document are byte for byte the same; a not-valid thread block is not rewritten.
- **Message** (`test/core/protocol/`): `previewCommentRetarget` with each malformed field (rank 0,
  a position that is not `line:column`, `end` before `start`, empty and 10 001-character text, no
  thread id) is dropped.
- **Page** (`test/page/modules/`):
  - a found target shows two grips; dragging the end grip across a token span and a line break
    sends the new positions and text; the start grip stops one character short of the end, at the
    block's first character, and at 10 000 characters; Escape cancels and sends nothing; a refusal
    puts the highlight back and shows the reason; the block's `textContent` is unchanged;
  - in an admonition, the grips sit on the target only;
  - no grips with comments hidden;
  - with the popover of a not-found thread open, a selection in its code block offers "Set target"
    beside Comment; after a press outside closed the popover, it is still offered for that thread
    until the selection collapses; it sends the thread id and target;
  - "Set target" is offered for a whole-block thread, and not for a thread with a found target, a
    text thread, a selection over 10 000 characters, or a selection in a mermaid fence.
- **Host** (`test/session/`, `src/host-memory/`): a retarget by grip and a "Set target" on a
  whole-block thread write the `<target>` in one undo step; refusals with their texts: changed
  text, a code block outside the markers, a text thread, an open edit, a read-only file, comments
  turned off.
- **Real VS Code** (`test/integration/`): drag the end grip of a code target, the file holds the
  new `<target>` and the code unchanged, one undo restores it; delete the passage, "Set target" on
  a new selection, the badge goes and the highlight shows. These run in CI only on `main` or a
  dispatch: `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` shows the grips of the code-target
  thread part (1) adds; the visual jobs run because `src/page/` changes.
- **Performance**: `REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update` and `just preflight`.

## Questions for the Chief of Staff

1. **When the grips show.** Always on a found code target's highlight, or only while its popover
   is open? The answers say "drag the ends of the highlight" and leave this open; showing them
   only with the popover open keeps the code readable, always showing them makes the move
   discoverable.
2. **Keyboard.** The grips are pointer only as written. Is a keyboard way to move a found target
   needed (for example Shift+arrow keys on a focused grip), or is it out of scope here?
3. **A selection in another code block of the same container.** For a whole-block thread whose
   markers wrap a container with several code blocks, the specification lets "Set target" pick any
   code block between the markers (the `block` rank of the format). Confirm, or limit it to the
   code block the thread's badge sits on?
