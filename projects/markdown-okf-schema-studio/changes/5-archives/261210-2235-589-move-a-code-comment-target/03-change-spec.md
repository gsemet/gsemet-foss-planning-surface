# Move or set the target of a comment on a code block

Short name: `code-comments` (retarget part). Repository: `markdown-okf-schema-studio`, base: the
branch of `comments-on-a-passage-of-a-code-block` (CR-588), stacked on it in batch-14 (answers 20
and 23). This change request is part (2) of the split of answer 20: it needs the `<target>` format,
the finding again, the highlight and "Target not found" that part (1) delivers, and changes none of
them. Next in the stack: `move-a-text-comment-edges` (answer 28).

In this specification, "answer N" is an entry of `02-answers.md`; "decision N" is an entry of the
list below. A **container** is any block that holds a code block and is not the code block itself:
a list, an admonition, a quote, or another directive holding a code block (a card, a tab, a
figure) (answers 27 and 29).

## Goal

After part (1), a reviewer can comment an exact passage of a code block, and a thread whose passage
can no longer be found stays on the whole block with "Target not found". But nobody can say "no,
this argument, not that one": the target is fixed for life, and a lost target can only be
recreated by deleting the thread and losing its discussion.

After this change the reviewer:

- **drags the ends of the highlight** of a found target to move or resize it, to the character,
  inside the same code block, while the thread popover is open, when the thread's markers wrap the
  code block itself (answers 10 and 25, "Tirer les bords", "Bulle ouverte");
- **uses "Set target"**: with the thread popover open, selects a passage in a code block and
  presses "Set target", for a thread that has a target, found or not, in a code block on its own
  or in a container, and for a thread with no target whose markers wrap the code block itself
  (answers 13 and 30). Code in a container has no grips: "Set target" is its only way (answers 27
  and 29).

Either way the code is never altered: only the thread's `<target>` element is written, as one undo
step, and the markers stay where they are (answer 1).

## Decisions of the grill (02-answers.md)

1. visuals-Q1 (answer 1), code: the code is not altered; the thread sits on the whole block and its
   `<target>` points at the passage. A retarget writes only the `<target>`.
2. visuals-Q2 and visuals-Q3 (answers 2 and 3), diagram and image: not in this change; the grips and
   "Set target" of their targets belong to their own change requests.
3. visuals-Q4 (answer 4): the split code, image, diagram; this is part of the code one.
4. visuals-Q5 (answer 5): a moved or set target is still an exact passage, to the character.
5. visuals-Q6 (answer 6): its second half, "the user can move or resize the target afterwards", is
   what this change delivers: the grips for a found target, "Set target" for any target.
6. visuals-Q7 (answer 7): batch-14.
7. code-comments-Q1 (answer 8): the `StRS-MDOKFSTUDIO-REVIEW-003` rationale line approved there is
   written by part (1); this change does not touch it.
8. code-comments-Q2 (answer 9): a Studio version older than part (1) shows a thread with a target as
   orphaned, never rewritten. A retarget writes the same format, so nothing changes for older
   versions.
9. code-comments-Q3 (answer 10): moving and resizing are by dragging the ends of the highlight, not
   by a Move target button.
10. code-comments-Q4 (answer 11) and the tie rule (answer 14): unchanged; after a retarget the new
    stored `start` is the position the nearest-occurrence search starts from.
11. code-comments-Q5 (answer 12): "Target not found" shows on the badge and in the popover
    (part 1). A successful "Set target" makes the thread found again: the badge and the line go,
    the highlight shows.
12. code-comments-Q6 (answer 13), with answer 30: "Set target" is offered, with the thread popover
    open, when a passage is selected in a code block, for a thread that already has a target (found
    or not, in a code block on its own or in any container), and for a thread with no target whose
    markers wrap the code block itself. Never for a thread with no target whose markers wrap a
    container.
13. code-comments-Q7 (answer 15): a press outside closes the popover as today
    (`SwRS-MDOKFSTUDIO-REVIEW-218`); "Set target" stays offered for the thread that was last open
    until the selection made in the block collapses.
14. code-comments-Q8 (answer 16), code inside a container: the target is always in a code block,
    never in the container's text (part 1 highlights only the target); "Set target" is offered only
    for a thread whose two markers stand on their own lines (block markers, as `WHOLE_BLOCKS` and
    the widening to a top-level block of `src/core/comments/inFilePlacement.ts` write them), never
    for a thread whose markers sit inside a line of text.
15. code-comments-Q9 (answer 17), review skill: delivered by part (1); a retarget changes nothing the
    skill reads (`comment.py` reads the `<target>` as part (1) defines it).
16. code-comments-Q10 (answer 18), over 10 000: a selected passage longer than 10 000 offers no
    "Set target"; a grip stops when the target would exceed 10 000. The limit is on the selected
    passage or the target, not on the block, in the unit of `MAX_BODY_LENGTH`
    (`src/core/comments/commentModel.ts`): the JavaScript string length, UTF-16 code units, as in
    part (1). A grip moves by code point (a character outside the BMP is one step).
17. code-comments-Q11 (answers 19 and 24): the owner approves adding "or moves its target" to the
    normative sentence of `StRS-MDOKFSTUDIO-REVIEW-003`, with a path step; written here. See
    "Requirements".
18. code-comments-Q12 (answer 20): two change requests stacked in batch-14; this one is the grips
    and "Set target".
19. Settled by the Chief of Staff (answer 21), with part (1)'s answers 21 and 26: the `block` rank
    counts exactly the blocks part (1) counts: fenced code (backtick or tilde), indented code,
    `{code}`, `{code-block}`, `{sourcecode}` and `{code-cell}`; never diagram fences, math or
    `{literalinclude}`. A retarget writes the rank of the code block the new target is in, counted
    that way.
20. Settled by the Chief of Staff (answer 22): the page has no read-only state; grips and "Set
    target" are offered where Reply is offered, and a retarget of a read-only file is refused by
    the host as today. No page test of a read-only state.
21. Answer 23: only the retarget part; the format, creation, finding again, highlight and "Target
    not found" are part (1).
22. code-comments-Q13 (answer 25): the grips show only while the thread's popover is open, never on
    a highlight whose popover is closed.
23. code-comments-Q14 (answer 26): no keyboard way to move a target; pointer only, out of scope.
24. code-comments-Q15/Q16 (answer 27): code in a list or an admonition takes no grips; its target,
    found or not, is moved with "Set target", and any code block between the thread's markers can
    be picked (the `block` rank of part 1's format). The list or admonition text never takes a
    target, and the content is never altered by an HTML comment.
25. code-comments-Q17 (answer 28): draggable edges for prose comments are a separate change request
    (`move-a-text-comment-edges`), after this one; out of scope here.
26. Settled by the Chief of Staff (answer 29): quotes and the other directives that hold a code block
    (card, tab, figure) are treated like lists and admonitions (decision 24): "Set target", no
    grips.
27. Settled by the Chief of Staff (answer 30): see decision 12; this is the rule the page and the
    host both apply.
28. Settled by the Chief of Staff (answer 31): a retarget message naming a thread the document does
    not hold is refused with "The document changed meanwhile. Try again.", writing nothing.
29. Settled by the Chief of Staff (answer 32): with a draft in the reply box, a press outside asks
    Discard or Keep editing as today (`SwRS-MDOKFSTUDIO-REVIEW-218`); the selection still offers
    "Set target" for that thread, and pressing it keeps the draft.

What CR-543 and part (1) settled still holds: writes through the editor buffer as one undo step,
the refusals and their texts, `preview.showComments`, and a target never looked for outside its
thread's own code block by a read.

## What the reviewer sees and does

### Grips (`src/page/modules/`)

- While the popover of a thread with a found code target is open, its highlight shows a grip at
  each end: one before the first character, one after the last, inside the code
  (`commentPlacements.ts`, beside the highlight part (1) adds). Closing the popover hides them
  (decision 22). The grips are offered where the popover offers Reply (the writable hooks of
  `installCommentThreads` in `commentThreads.ts`), never while comments are hidden (toolbar
  Comments off or `preview.showComments` off, `SwRS-MDOKFSTUDIO-REVIEW-230`).
- Grips are offered only when the thread's markers wrap the code block itself. When the markers
  wrap a container, the highlight takes no grips and the target is moved with "Set target"
  (decisions 24 and 26).
- Dragging a grip moves that end to the character under the pointer, by code point, across token
  spans and lines, the highlight following live. The end stops:
  - at the first and last character of the code block's text (a target stays in its code block);
  - one character short of the other end (a target holds at least one character, as part (1)'s
    format requires);
  - where the target would exceed 10 000 UTF-16 code units (decision 16).
- Line numbers and the filename label are never part of the target, as for creation in part (1).
- Releasing the grip sends the new target (rank, `start`, `end`, text) to the host. Until the host
  answers, the highlight stays at the new place; a refusal puts it back at the stored target and
  shows the reason as an alert, like a refused Resolve (`SwRS-MDOKFSTUDIO-REVIEW-086`). Releasing
  where the drag started sends nothing. Escape during a drag cancels it and sends nothing.
- Pressing a grip does not close the popover and does not start a text selection; the popover
  stays open during and after the drag.
- Pointer only: no keyboard way to move a grip (decision 23).

### Set target (`src/page/modules/commentCompose.ts`, `commentThreads.ts`)

- With the popover of a thread open, a non-collapsed selection whose two ends are in the text of
  one code block offers a "Set target" button beside the Comment button, when that thread:
  - has a code target, found or not, wherever its markers sit; or has no target and its markers
    wrap that code block itself (decisions 12 and 27); and
  - has its two markers on their own lines (decision 14); and
  - holds that code block between its markers. In a container with several code blocks, any of
    them can be picked; the target moves to that block's rank (decision 19).
- Pressing outside the popover to select closes it as today; "Set target" stays offered for the
  thread that was last open until the selection collapses (decision 13). With a draft in the reply
  box, the press outside asks Discard or Keep editing as today, and the selection still offers "Set
  target" for that thread; pressing it keeps the draft (decision 29). Opening another thread's
  popover makes that thread the one "Set target" applies to.
- Not offered: a selected passage over 10 000 UTF-16 code units (decision 16), a selection that
  leaves the code block, a selection in a container's text, a selection in a diagram fence, math or
  `{literalinclude}` output, a thread with no target whose markers wrap a container, a thread whose
  markers sit inside a line of text, a code block outside the thread's markers, with comments
  hidden.
- Pressing "Set target" sends the thread id and the target (rank, `start`, `end`, text) to the
  host; the button waits for the answer, a refusal shows its reason as an alert and changes
  nothing.

### Host (`src/session/features/comments.ts`, `documentComments.ts`, `src/core/comments/`)

- A new page message, `previewCommentRetarget`, carries the thread id and the code target; it is
  validated in `src/core/protocol/pageToHost.ts` like part (1)'s target of a create
  (`SwRS-MDOKFSTUDIO-REVIEW-054`: rank at least 1, `line:column` positions, `end` not before
  `start`, text of length 1 to 10 000 by `MAX_BODY_LENGTH`, a thread id) and a malformed one is
  dropped. It is routed as a `comment` message in `src/session/pageMessages.ts` and handled
  whatever revision of the document it names (stated in the new SwRS below).
- The host writes, in one edit list, one undo step, through the existing path
  (`SwRS-MDOKFSTUDIO-REVIEW-228`):
  - for a thread with a target, the new `<target>` element in place of the old one;
  - for a thread without one, a `<target>` inserted after the thread block's header line and
    before its first `<comment>`.
  The markers, the messages, the code and the rest of the document stay byte for byte the same.
  The pure planner sits in `src/core/comments/` beside part (1)'s target serialization in
  `inFileFormat.ts`.
- Before writing, the host refuses with "The document changed meanwhile. Try again."
  (`DOCUMENT_CHANGED` of `documentComments.ts`), writing nothing, when:
  - the document holds no thread with the sent id (decision 28);
  - the text at the sent positions in the code block named by the rank, in the open buffer, is not
    the sent text, or that code block is not between the thread's markers;
  - the thread has no target and its markers wrap a container, not the code block itself
    (decision 12);
  - the thread's markers stand inside a line of text, or the thread is orphaned.
  The other refusals and their texts are today's: an open edit, a read-only file, review comments
  turned off (`SwRS-MDOKFSTUDIO-REVIEW-230`), a thread block that is not valid (never rewritten,
  `FIX_THREAD_BLOCK` of `inFileThreads.ts`).
- After the write, the threads are posted again as today; the thread's target is found at its new
  place.

### Render (`src/core/render/`)

Nothing changes in the rendered HTML: the grips and the "Set target" button are added by the page.

### Overlaps in batch-14

CR-586 (`comment-highlight-exact-remaining-cases`) changes `docs/user/review-comments.md` and
`src/page/modules/`. This change is stacked on CR-588 (part 1) and rebases through it: whichever of
CR-586 and CR-588 merges first, CR-588 rebases on it, then this change rebases on CR-588.
`move-a-text-comment-edges` is next in the stack, on top of this one.

## Out of scope

- Moving a thread to a code block outside its markers, or moving its markers.
- Grips or "Set target" for image frames and diagram elements: their change requests.
- Changing what part (1) delivers: the format, creation, the finding again, the highlight, "Target
  not found", the review skill.
- Retargeting a text thread (markers inside a line) or a thread of a `.comments.json` file (a thread
  of a comments file takes no target).
- Removing a target to turn a thread back into a whole-block thread.
- Setting a target on a thread with no target whose markers wrap a container (decision 12).
- Showing grips in VS Code's text editor.
- A keyboard way to move a target (decision 23).
- Draggable edges for prose comments: `move-a-text-comment-edges`, after this one (decision 25).
- Grips on code in a container (decisions 24 and 26: "Set target" there).

## Requirements (`requirements/`)

Read `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md` ("During a
change", "Approved requirements") first.

- Approved StRS altered, with the owner's agreement (decision 17): `StRS-MDOKFSTUDIO-REVIEW-003`
  (`requirements/tiers/strs/review-annotations/StRS-MDOKFSTUDIO-REVIEW-003.md`).
  - Normative sentence and `description`, before: "When a reviewer selects text in the preview and
    saves a comment, or replies to, resolves, reopens or deletes a thread, the Studio SHALL write
    …". After: "When a reviewer selects text in the preview and saves a comment, or replies to,
    resolves, reopens or deletes a thread, or moves its target, the Studio SHALL write …", the rest
    unchanged.
  - Rationale and constraints: a new line "A thread of a comments file takes no target."
  - Use case diagram: the line `Reviewer->>Page: reply, resolve, reopen or delete (confirmed)`
    becomes `Reviewer->>Page: reply, resolve, reopen, delete (confirmed) or move its target`.
  - A path step in Path S2, after "The thread popover is open": the reader drags an end of the
    highlight of a code target, or selects a passage and presses Set target, and the host writes
    the new target into that thread block only (the new SwRS below), with its refusal option.
  - `approved_by` and `approved_at` are set again as "Approved requirements" says, on top of the
    value part (1) sets; the PR body lists it under "Approved requirements changed", and the
    owner's review is requested.
- New SwRS (`okfreq new … --lifecycle proposed`, scope review-annotations, deriving from
  `StRS-MDOKFSTUDIO-REVIEW-003`):
  - the grips: only while the popover is open, only when the markers wrap the code block itself
    (none on code in a container), the stops, by code point, live highlight, send on release, a
    refusal puts back, Escape cancels;
  - "Set target": when offered (decision 12: any thread with a target, wherever; a thread with no
    target on the code block itself), any code block between the markers, the thread it applies to
    surviving the popover and a draft, not offered over 10 000 or for a text thread or for a thread
    with no target on a container;
  - `previewCommentRetarget`: its validation, and that it is handled whatever revision of the
    document it names;
  - the host's retarget write: only the `<target>`, one undo step, its refusals, an unknown thread
    id included.
- SwRS to update, markers moved with the code: `SwRS-MDOKFSTUDIO-REVIEW-054` (validation of the
  retarget message beside the create), `-230` (no grip or "Set target" with comments turned off,
  the retarget refused), `-228` (a retarget is one undo step), `-218` (a press outside with a draft
  keeps "Set target" offered), the SwRS of part (1) on "Target not found" (gone after a successful
  "Set target"); every SwRS whose `@implements_req` sits in a touched function is checked.
  `-069` (superseded) and `-073` (deprecated) are not touched.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Documentation, glossary, changelog

- `docs/user/review-comments.md`: moving or resizing a code target with the grips while the
  popover is open, and "Set target" for any target, a whole-block thread on a code block, or code
  in a container.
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
  a position that is not `line:column`, `end` before `start`, empty and 10 001-code-unit text, no
  thread id) is dropped; a well-formed one naming an older revision is accepted.
- **Page** (`test/page/modules/`):
  - a found target shows no grip with its popover closed and two grips with it open; closing the
    popover hides them; dragging the end grip across a token span and a line break sends the new
    positions and text and leaves the popover open; the start grip stops one character short of
    the end, at the block's first character, and at 10 000 code units; a grip steps over an emoji
    in one move; Escape cancels and sends nothing; a refusal puts the highlight back and shows the
    reason; the block's `textContent` is unchanged;
  - a found target in a code block inside an admonition, one inside a list item, and one inside a
    quote show no grips with the popover open; a selection in that code block offers "Set target"
    and sends the thread id and target; with two code blocks in the admonition, a selection in the
    second sends rank 2; a selection in the admonition's text offers no "Set target";
  - a thread with no target whose markers wrap an admonition: a selection in its code block offers
    no "Set target";
  - no grips with comments hidden;
  - with the popover of a not-found thread open, a selection in its code block offers "Set target"
    beside Comment; after a press outside closed the popover, it is still offered for that thread
    until the selection collapses; with a draft in the reply box, the press outside asks Discard or
    Keep editing and "Set target" is still offered, the draft kept; it sends the thread id and
    target;
  - "Set target" is offered for a whole-block thread on a code block and for a thread with a found
    target on a code block, and not for a text thread, a selection over 10 000 code units, or a
    selection in a mermaid fence.
- **Host** (`test/session/`, `src/host-memory/`): a retarget by grip and a "Set target" on a
  whole-block thread write the `<target>` in one undo step; a "Set target" on a thread with a
  target whose markers wrap an admonition with two code blocks writes `block="2"` when the second
  is picked; refusals with their texts: an unknown thread id, changed text, a code block outside
  the markers, a thread with no target on a container, a text thread, an open edit, a read-only
  file, comments turned off.
- **Real VS Code** (`test/integration/`): drag the end grip of a code target, the file holds the
  new `<target>` and the code unchanged, one undo restores it; delete the passage, "Set target" on
  a new selection, the badge goes and the highlight shows. These run in CI only on `main` or a
  dispatch: `gh workflow run ci.yml --ref <branch> -f heavy=true` before the PR is ready.
- **Visual**: `test/visual/fixtures/45-review-threads.md` shows the grips of the code-target
  thread part (1) adds, with its popover open; the visual jobs run because `src/page/` changes.
- **Performance**: `SwRS-MDOKFSTUDIO-REVIEW-223`, `-224` and `-231` still pass.
- `just requirements-lint`, `just requirements-update` and `just preflight`.

## Questions for the Chief of Staff

None.
