# Drag the start or the end of a comment on text

Short name: `move-a-text-comment-edges`. Destination: running batch `batch-15`, after the
requirements rework and CR-619; the owner decides the place. It stacks on the archived CR-589
(`move-a-code-comment-target`), which delivered the grips on code targets and is on `main`.

Code read at `cb488e09` (`main`). Requirement ids are the ones of that commit: CR-620 renumbers them,
so the Driver looks each one up in its committed mapping.

## Goal

A reviewer selected the wrong words for a comment. Today they must delete the thread and write it
again. With this change they put the pointer on the highlight, take the grip at its start or its end,
drag it to the right character and release. The thread, its messages and its state stay; only the
passage it covers changes. One undo puts the former passage back.

On a code target, CR-589 moves the passage by rewriting the `<target>` element. A thread on normal
text has no such element: its passage is what stands between its two markers,
`<!-- COMMENT:<id>:start -->` and `<!-- COMMENT:<id>:end -->`. Here the markers move.

## Decisions of the grill (02-answers.md)

Grilled with the owner, 2026-12-15.

| Id | Decision | Where in this specification |
| --- | --- | --- |
| Q1 | The grips show on hover of the highlight, or when the thread is selected or open. Nothing is permanent in the page. | "When the grips show" |
| Q2 | Only threads on normal text inside one block: paragraph, heading, cell text. Multi-block threads and threads on images, diagrams or code keep their present behaviour. | "Which threads have grips" |
| Q3 | An edge dragged past the other edge, or out of the block, stops at the limit: at least one character apart, inside the block. No swap, no message. | "During the drag" |
| Q4 | One retarget at the end of the drag, one undo step, the same mechanism as CR-589. Nothing is written during the drag. | "On release", "Host" |
| Destination | Batch `batch-15`, after the requirements rework and CR-619. | "Order and overlaps" |

The request itself (`code-comments-Q17`, 2026-12-10) sets the gesture: the start or the end of the
highlight, dragged with the mouse.

## What the reviewer sees and does

### Which threads have grips

A thread has grips when all of these hold:

- it is a thread of the document, with its two markers found, and both stand in the text of the same
  paragraph, heading or table cell;
- its passage is normal text: not a code target, an image, a picture frame or a diagram;
- the preview can write: the rule CR-589 uses, grips where the popover offers **Reply**;
- comments are shown (`SwRS-MDOKFSTUDIO-REVIEW-230`).

Every other thread behaves as before this change. Code targets keep their own grips, shown only while
the popover is open, and picture frames keep theirs.

### When the grips show

- While the pointer is on any part of the thread's highlight, or on one of its grips, so that the
  pointer can reach a grip without losing it.
- While the thread's popover is open, wherever the pointer is.
- "Selected" is question 1.

One grip stands at the start of the passage and one at its end, also when the highlight is cut into
several marks (bold text, a link, inline code). Out of these states, the page holds no grip and no
other sign of one. Showing or removing grips does not change the text of the page, what a copy gives,
or the layout of the line. The look is that of the code grips (`data-okf-comment-grip`).

### During the drag

The drag is the one of CR-589, in `src/page/modules/codeRetarget.ts`:

- a press on a grip starts no text selection, does not open, close or toggle the popover, and the
  click that follows the release is not a click on the highlight;
- an open popover is hidden during the drag and shows again on release; a closed one stays closed;
- the highlight follows the pointer, by whole characters (a character outside the BMP is not split);
- nothing is sent to the host and nothing is written.

| The pointer is | The dragged edge |
| --- | --- |
| before the first character of the block | stops at the first character |
| past the last character of the block | stops at the last character |
| in another block, or in another cell of the table | stops at the limit of its own block or cell on that side |
| past the other edge | stops one character short of it; the edges never swap |

No message is shown at a limit. The 10 000 character limit of code targets does not apply: the block
is the limit. Escape cancels the drag, puts the highlight back and sends nothing.

### On release

- Released where the drag started: nothing is sent.
- Otherwise one message is sent. The highlight stays at the new place, and **Reply**, **Resolve** and
  **Delete** of that thread are disabled, until the host answers.
- A refusal, or no answer within 15 seconds (`ANSWER_TIMEOUT_MS`), puts the highlight back. The reason
  shows as an alert in the popover, as for a code target. The case of a closed popover is question 2.

The host may place a marker a little away from the drop point, because some constructs cannot hold one:
an edge inside inline code, inline math, a role, an image or a bare URL goes just outside the whole
construct. This is the rule a new comment already follows (`SwRS-MDOKFSTUDIO-REVIEW-226`). After the
answer, the highlight shows the passage between the markers as written.

## What changes, area by area

### Page (`src/page/modules/`)

- **New module**, for example `textRetarget.ts`: the hover state, the two grips of a text thread and
  the limits inside a block. The parts common with `codeRetarget.ts` (grip element, pointer handling,
  Escape, pending answer, timeout) are shared, not copied. `commentThreads.ts` (694 lines) only wires
  it, next to `installCodeRetarget` and `installImageRetarget`.
- `commentPlan.ts` and `commentPlacements.ts`: today a text thread is highlighted between its two
  marker elements (`between`). During a drag, and until the answer, the plan takes the dragged range in
  their place. The dragged thread takes its text first, as a dragged code target does, so that an
  overlapping thread does not hide the result.
- `commentCompose.ts`: the new passage is described by the code that describes a selection for a new
  comment (`selectionOf`, `CommentSelection`), made usable from the new module. No second description
  of a passage is written.
- `commentThreadData.ts`: the new posted value (below) is added to `RETARGETS`.
- `src/core/preview/styles/reviewCommentStyles.ts`: the grip rules apply outside a code block.

### Protocol (`src/core/protocol/`)

- `hostToPage.ts`, `PostedCommentThread.retarget`: one more value, for example `"text"`, posted for a
  thread that meets the document-side conditions of "Which threads have grips". The page shows no text
  grip without it.
- `pageToHostMessages.ts` and `pageToHost.ts`, `previewCommentRetarget`: the same message, with a third
  kind of target, for example `{ kind: "text", selection }`, where `selection` is the range
  `CommentSelection` of a creation. It is validated by the checks the creation message uses.
- The message stays behind the same mode gate (`src/session/modeGate.ts`, `"reading-write"`).

### Host (`src/session/features/`, `src/core/comments/`)

- `inFileSource.ts`: `findRetargetable` flags only markers on lines of their own. It also flags a
  thread whose two markers stand in the text of one paragraph, heading or cell.
  `postedDocumentThreads` (`documentComments.ts`) posts it.
- **New planner** in `src/core/comments/`, in its own file: from the source, the thread id and the
  selection, it gives the edits that remove the two markers and write them at the new places. It reuses
  the placement rules and the render check of `inFilePlacement.ts` (`planNewThread`); the part that
  places markers is separated from the part that writes a new thread block.
- `comments.ts`, `handleRetarget`: a third branch beside `planImageRetarget` and `planCodeRetarget`.
  The file has 764 lines of 800: the logic goes in `documentComments.ts` or a file of its own.
- The write goes through `editDocument`, as for CR-589: one edit list, one undo step
  (`ownUndoStep`), on the open document. Saving stays the reviewer's action.

What the host guarantees:

- only the two markers of that thread move. The thread block, the other threads and their markers, and
  the text of the document stay byte for byte;
- the rendered page without its comments is the same before and after;
- the markers stay in the block the thread was in. A message that names another block, several blocks,
  an empty passage, or a thread without text grips is refused, whatever the page showed;
- a message of an older revision is applied only when the passage is placed exactly and is the only
  one that matches (`onlyPassage`), as for a new comment.

| Refused when | Reason shown |
| --- | --- |
| the thread is gone, or the document changed and the passage is no longer sure | the standing text "The document changed meanwhile. Try again." |
| a Markdown edit is open in the preview | the standing text "Save or cancel the open Markdown edit before changing a thread." |
| comments are turned off by the setting | the standing text "Review comments are turned off (preview.showComments)." |
| no valid place exists for a marker, or the passage is not inside the thread's block | the standing text "The comment cannot be placed here." (see question 5) |

A refused retarget writes nothing.

### Hosts and settings

| Case | Grips | Write |
| --- | --- | --- |
| VS Code, writable preview | yes | in the open document, one undo step |
| Any preview where the popover offers no **Reply** | none | refused by the mode gate |
| `preview.showComments` off, or comments hidden by the button | none | refused when the setting is off |
| Studio embedded in a web application | as the host's popover offers **Reply** or not; same page code | through that host's own document store |

## Order and overlaps

- **The requirements rework** (CR-620, then the `rewrite-requirement-texts-*` items, part 3b of which
  holds the review texts) comes first. New requirements follow its wording rules and scopes.
- **CR-619** (`edit-mode-and-diagrams-near-viewport`) comes first. It may change how the compose box
  opens, so `commentCompose.ts` is read again on its result.
- **CR-617** (`comment-actions-do-not-render`) changes `inFilePlacement.ts`, the callers of
  `planNewThread` and the thread-only updates. The two are never in flight at once. `02-answers.md`
  does not order them: see question 6.

## Out of scope

- Threads over several blocks, and any change to the grips of code targets, pictures or diagrams.
- Moving a comment to another block, and moving both edges at once.
- "Set target" for a thread on text.
- A keyboard or touch way to move an edge: the grips are for the pointer, as in CR-589.
- Any change to the format of the markers or of the thread block.
- The writing skill: no rendered syntax changes.

## Requirements (`requirements/`)

- New SwRS (`okfreq new … --lifecycle proposed`, in the review scope, under
  `StRS-MDOKFSTUDIO-REVIEW-003`): one for the grips of a text thread (which threads, when they show,
  limits, release, cancel, refusal), one for the host's move of the two markers (what moves, what stays
  byte for byte, one undo step, refusals).
- Changed: `SwRS-MDOKFSTUDIO-REVIEW-243` (the retarget message also takes a text target). Read again,
  and corrected where they say otherwise: `-226` (placement), `-228` (undo), `-230` (hidden comments),
  `-241` (its grips are those of code targets), `-257` (thread-only changes).
- `StRS-MDOKFSTUDIO-REVIEW-003` is `approved` and already says that the reviewer moves the target of a
  thread, in one undo step. Its text is not changed. If the rework leaves it without that sentence, the
  Driver asks: an approved requirement changes only with the owner's recorded agreement.
- Code and tests carry `@implements_req` and `@tests_req`; then `just requirements-update` and a dated
  entry in `requirements/tiers/log.md`.

## Documentation, glossary, changelog

- `docs/user/review-comments.md`, "Move or set the passage": the grips of a comment on text, when they
  show, their limits. The sentence that a thread "whose markers stand inside a line of text" takes no
  target, and the one that the markers stay as they are, are corrected.
- `.agents/glossary/common.md`, "Grip": the grips of a text thread.
- `CHANGELOG.md`, `## Unreleased`: one `feat:` line.

## Evidence

| # | What | Proof |
| --- | --- | --- |
| 1 | When grips show (Q1) | Page test: none at rest; two on hover of any mark of the highlight; still there with the pointer on a grip; gone when it leaves; two while the popover is open; none when comments are hidden or the preview is read-only. The block's text content is the same in each state. |
| 2 | Which threads (Q2) | Page and session tests, one case each: paragraph, heading, table cell have grips; a thread over two blocks, on an image, on a diagram, on a code block has no text grip. `test/page/modules/codeRetarget.test.ts` stays green with no assertion weakened. |
| 3 | Limits (Q3) | Page test, one case for each row of the table in "During the drag", for both edges, with no alert and no swap. |
| 4 | One message (Q4) | Page test: none during the drag, one on release, none on Escape or on a release at the start; a refusal and the 15 second timeout put the highlight back. |
| 5 | The host's write | Core tests of the new planner and cases in `test/session/retargetComments.test.ts`: each edge moved both ways, in a paragraph, a heading and a cell; an edge dropped in inline code, bold text and a link; another thread in the same block. Each compares the whole source after the write and the rendered page without comments. |
| 6 | Refusals | Session test, one case for each row of the refusal table, and a forged message for another block: the document is unchanged. |
| 7 | Protocol and mode | `test/core/protocol/pageToHost.test.ts` and `test/session/modeGate.test.ts` with the text target, valid and not valid. |
| 8 | A real window | A new real input scenario beside `scenarioCommentRetarget` (`test/integration/realInput/codeRetarget.ts`), registered in `run.ts` and `test/shared/realInputNames.ts`: hover, drag the end grip with the mouse, the markers move in the open document; one undo gives back the former text exactly. |
| 9 | The look | Visual scenarios, light and dark, of a text thread with its grips, in a paragraph and in a cell. The existing reference images do not change. |
| 10 | Documents | `docs/user/review-comments.md`, the glossary and the changelog read at the head under test. |
| 11 | Gates | `just check`, `just requirements-lint`, `just preflight`, and the heavy CI jobs on the branch: `gh workflow run ci.yml --ref <branch> -f heavy=true`. |

Images kept as evidence show no username and no home folder.

## Questions for the Chief of Staff

Each gives a proposal; none is decided here.

1. **"Selected" (Q1).** The page has no selected state: a thread is hovered, open, or its highlight has
   the keyboard focus. Does "selected" mean that focus? Proposal: yes.
2. **A refusal with the popover closed.** A drag started on hover has no popover to show the reason.
   Proposal: open the thread's popover with the alert.
3. **Other text blocks (Q2).** The answer names paragraph, heading and cell text. Are the text of a
   list item, of a quote and of a note included when the passage stays inside one of their paragraphs
   or items? Proposal: yes.
4. **Threads of a `.comments.json` file.** They have no markers: the page finds them by their quote. Do
   they get grips on text? Proposal: no, as they have none for code. The specification is written so.
5. **No place inside the line.** For a new comment, when no place inside the text keeps the page the
   same, the markers go around the whole block. For a drag this would comment more than the reviewer
   chose, and the thread would lose its grips. Proposal: refuse with "The comment cannot be placed
   here.", as the specification says. Related: a thread whose markers already stand around one whole
   paragraph or heading, on lines of their own, has no grips as written here. Should it?
6. **Render after the write, and order with CR-617.** Today an update without a render covers a
   retarget only when the edits are in the thread block, so moved markers cause a normal render of the
   document. CR-617 removes such renders for the other comment actions. Must this move also be applied
   without a render? Proposal: yes, with this change after CR-617, proved by a count of 0 renders in
   `test/session/threadChangeSession.test.ts` and by the same page as a full render.
