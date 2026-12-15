# Drag the start or the end of a comment on text

Short name: `move-a-text-comment-edges`. Destination: running batch `batch-15`, after the
requirements rework, CR-619 and CR-617; the owner decides the place. It stacks on the archived CR-589
(`move-a-code-comment-target`), which delivered the grips on code targets and is on `main`.

Code read at `cb488e09` (`main`). Requirement ids are the ones of that commit. CR-620 renumbers them:
each one is looked up in its committed mapping, `requirements/id-mapping-2026-12.csv`.

## Goal

A reviewer selected the wrong words for a comment. Today they must delete the thread and write it
again. With this change they put the pointer on the highlight, take the grip at its start or its end,
drag it to the right character and release. The thread, its messages and its state stay; only the
passage it covers changes. One undo puts the former passage back.

On a code target, CR-589 moves the passage by rewriting the `<target>` element. A thread on normal
text has no such element: its passage is what stands between its two markers,
`<!-- COMMENT:<id>:start -->` and `<!-- COMMENT:<id>:end -->`. Here the markers move.

## Decisions (02-answers.md)

Q1 to Q4 are `move-a-text-comment-edges-Q1` to `-Q4`, grilled with the owner on 2026-12-15. S1 to S7
are the routine gaps the Chief of Staff settled the same day, in the order of `02-answers.md`.

| Id | Decision | Section |
| --- | --- | --- |
| Q1 | The grips show on hover of the highlight, or when the thread is selected or open. Nothing is permanent in the page. | "When the grips show" |
| Q2 | Only threads on normal text inside one block: paragraph, heading, cell text. Multi-block threads and threads on images, diagrams or code keep their present behaviour. | "Which threads have grips" |
| Q3 | An edge dragged past the other edge, or out of the block, stops at the limit: at least one character apart, inside the block. No swap, no message. | "During the drag" |
| Q4 | One retarget at the end of the drag, one undo step, the same mechanism as CR-589. Nothing is written during the drag. | "On release", "Host" |
| S1 | "Selected" in Q1 means hovered, open, or keyboard focus on the highlight. | "When the grips show" |
| S2 | When a drag started from hover, with the popover closed, is refused, the thread's popover opens with the alert. | "On release" |
| S3 | Lists, quotes and notes are included when the passage stays inside one of their paragraphs or items. | "Which threads have grips" |
| S4 | Threads of a `.comments.json` file have no grips. | "Which threads have grips" |
| S5 | With no valid place inside the line, the drag is refused with "The comment cannot be placed here." A thread whose markers stand on their own lines around one paragraph or heading has grips too. | "Where the markers go", "Which threads have grips" |
| S6 | The move applies without a full render, like the other comment actions of CR-617. This change runs after CR-617; the two are never in flight together. | "No full render", "Order" |
| S7 | Requirement ids are looked up in the mapping of CR-620. | "Requirements" |

The request (`code-comments-Q17`, 2026-12-10) sets the gesture: the start or the end of the
highlight, dragged with the mouse.

## What the reviewer sees and does

### Which threads have grips

A **text block** is one paragraph, one heading or one table cell. A paragraph of a list item, a quote
or a note counts, and so does the text of a list item written without a paragraph of its own; the text
of a nested item is another block.

A thread has grips when all of these hold:

- it is a thread of the document, with its two markers found (not orphaned);
- all the text between its markers is in one text block;
- its passage is normal text: not a code target, an image, a picture frame or a diagram;
- the preview can write: the rule of CR-589, grips where the popover offers **Reply**;
- comments are shown (`SwRS-MDOKFSTUDIO-REVIEW-230`).

The test is on the text between the markers, not on where the markers stand, because a marker of a
one-block thread can be outside its block:

| Markers | Grips |
| --- | --- |
| Both inside the text block | yes |
| The start at the end of the text line before the block, or on a line of its own before it. Studio writes this today for a comment that starts at the first character of a paragraph. | yes |
| Both on lines of their own, around one paragraph or one heading | yes |
| Both on lines of their own, around a list, a quote, a note, a table or several blocks | no |

Every other thread behaves as before this change, threads of a `.comments.json` file included. Code
targets keep their own grips, shown only while the popover is open, and picture frames keep theirs.

### When the grips show

In one of these states, and in no other:

- the pointer is on any part of the thread's highlight, or on one of its grips, so that the pointer
  can reach a grip without losing it;
- the thread's popover is open, wherever the pointer is;
- the highlight has the keyboard focus (reached with Tab). Focus left by a mouse click does not count.

One grip stands at the start of the passage and one at its end, also when the highlight is cut into
several marks (bold text, a link, inline code). Outside these states the page holds no grip and no
other sign of one. Showing or removing grips does not change the text of the page, what a copy or an
export gives, the layout of the line, or the keyboard focus. The look is that of the code grips
(`data-okf-comment-grip`).

### During the drag

The drag is the one of CR-589, in `src/page/modules/codeRetarget.ts`:

- a press on a grip starts no text selection, does not open, close or toggle the popover, and the
  click that follows the release is not a click on the highlight;
- an open popover is hidden during the drag and shows again on release; a closed one stays closed;
- the highlight follows the pointer, by whole characters (a character outside the BMP is not split);
- nothing is sent to the host and nothing is written.

| The pointer is | The dragged edge |
| --- | --- |
| before the first character of the text block | stops at the first character |
| past the last character of the text block | stops at the last character |
| in another block, or in another cell of the table | stops at the limit of its own block or cell on that side |
| past the other edge | stops one character short of it; the edges never swap |

No message is shown at a limit. The 10 000 character limit of code targets does not apply: the block
is the limit. Escape cancels the drag, puts the highlight back and sends nothing.

### On release

- Released where the drag started: nothing is sent.
- Otherwise one message is sent. The highlight stays at the new place, and **Reply**, **Resolve** and
  **Delete** of that thread are disabled, until the host answers.
- Accepted: the highlight shows the passage between the markers as written. A closed popover stays
  closed.
- Refused, or no answer within 15 seconds (`ANSWER_TIMEOUT_MS`): the highlight goes back, and the
  reason shows as an alert in the thread's popover, as for a code target. If that popover is closed,
  it opens with the alert. When another thread's popover is open with a typed reply: question 1.

## Where the markers go

The host uses the placement rules of a new comment (`SwRS-MDOKFSTUDIO-REVIEW-226`), so a marker can
stand a little away from the drop point:

- an edge inside inline code, inline math, a role, an image or a bare URL goes just outside the whole
  construct, which joins the passage. The existing rule for a web address glued to the word before it
  applies too;
- a start at the first character of a paragraph goes to the end of the text line before it, or to a
  line of its own before the block: a comment there would open an HTML block. No text joins the
  passage, so this is a valid place, and the first character stays within reach (Q3).

A new comment has one more fallback: when no place in the text keeps the page the same, its markers go
around the whole block. A move does **not** take it when it would cover text the reviewer did not
choose: it is refused with "The comment cannot be placed here." Markers around the whole block are
accepted only when the passage asked for is the whole text of that paragraph or heading.

A thread whose markers stood on lines of their own takes markers in the text when its passage gets
shorter. The emptied marker lines are removed as **Delete** does (`planDelete`).

## What changes, area by area

### Page (`src/page/modules/`)

- **New module**, for example `textRetarget.ts`: the hover and focus states, the two grips of a text
  thread and the limits inside a block. The parts common with `codeRetarget.ts` (grip element, pointer
  handling, Escape, pending answer, timeout) are shared, not copied. `commentThreads.ts` (694 lines)
  wires it next to `installCodeRetarget` and `installImageRetarget`, and opens the popover on a
  refusal.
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

- `inFileSource.ts`: `findRetargetable` looks only at markers on lines of their own, and gives
  `"content"` when they wrap no code block. It also recognises a thread whose text between the markers
  is in one text block. `postedDocumentThreads` (`documentComments.ts`) posts it; today it drops
  `"content"` for a thread without a target.
- **New planner** in `src/core/comments/`, in its own file: from the source, the thread id and the
  selection, it gives the edits that remove the two markers and write them at the new places. It reuses
  the placement rules and the render check of `inFilePlacement.ts` (`planNewThread`); the part that
  places markers is separated from the part that writes a new thread block.
- `comments.ts`, `handleRetarget`: a third branch beside `planImageRetarget` and `planCodeRetarget`.
  The file has 764 lines of 800: the logic goes in `documentComments.ts` or a file of its own.
- The write goes through `editDocument`, as for CR-589: one edit list, one undo step
  (`ownUndoStep`), on the open document. Saving stays the reviewer's action.

What the host guarantees:

- only the two markers of that thread move, with the line breaks of a marker that leaves or takes a
  line of its own. The thread block, the other threads and their markers, and the text of the document
  stay byte for byte;
- the rendered page without its comments is the same before and after;
- the passage stays in the text block the thread was in. A message that names another block, several
  blocks, an empty passage, or a thread without text grips is refused, whatever the page showed;
- a message of an older revision is applied only when the passage is placed exactly and is the only
  one that matches (`onlyPassage`), as for a new comment.

| Refused when | Reason shown |
| --- | --- |
| the thread is gone, or the document changed and the passage is no longer sure | "The document changed meanwhile. Try again." |
| a Markdown edit is open in the preview | "Save or cancel the open Markdown edit before changing a thread." |
| comments are turned off by the setting | "Review comments are turned off (preview.showComments)." |
| no valid place exists for a marker, or the passage is not inside the thread's text block | "The comment cannot be placed here." |

These are the standing texts, none is new. A refused retarget writes nothing.

### No full render

The move is applied in the shown page by the thread-only update (`previewThreadChange`,
`SwRS-MDOKFSTUDIO-REVIEW-257`), as CR-617 leaves it.

- `classifyThreadChange` (`src/core/comments/threadOnlyChange.ts`) accepts a retarget only when its
  edits are in the thread block, and `classifyCreate` (`threadCreateChange.ts`) accepts insertions
  only. A moved marker fits neither: the host gets a rule for it, which gives an update with two
  removals, two additions and the line map.
- As for a creation, the rule compares the two pages the placement check rendered. Any difference
  other than the markers and the line numbers means a normal render.
- `ThreadChangeUpdate` already carries `remove` and `add`, and `src/page/features/threadChange.ts`
  applies both. Its format changes only if a case below cannot be written with it.
- The check renders with what the shown page was rendered with (`conf.py` extensions, included files,
  source path) and uses the chunk cache, as CR-617 does for a creation.
- The cases where CR-617 keeps the render keep it here too, for example a marker that touches list
  text, undo and redo, a hidden panel, or a refusal of the page. The result on the page is the same.

### Hosts and settings

| Case | Grips | Write |
| --- | --- | --- |
| VS Code, writable preview | yes | in the open document, one undo step, no full render |
| The same, with a `conf.py` that enables extensions | yes | the same |
| Any preview where the popover offers no **Reply** | none | refused by the mode gate |
| `preview.showComments` off, or comments hidden by the button | none | refused when the setting is off |
| Studio embedded in a web application | as the host's popover offers **Reply** or not; same page code | through that host's own document store |

## Order

This change starts when all of these are merged:

- **The requirements rework**: CR-620, then the `rewrite-requirement-texts-*` items. New requirements
  follow its wording rules and scopes.
- **CR-619** (`edit-mode-and-diagrams-near-viewport`). It may change how the compose box opens, so
  `commentCompose.ts` is read again on its result.
- **CR-617** (`comment-actions-do-not-render`). Both change `inFilePlacement.ts`; they are never in
  flight together. `inFilePlacement.ts`, `threadChanges.ts` and the callers of `planNewThread` are read
  again on its result.

## Out of scope

- Threads over several blocks, threads of a `.comments.json` file, and any change to the grips of code
  targets, pictures or diagrams.
- Moving a comment to another block, and moving both edges at once.
- "Set target" for a thread on text.
- A keyboard or touch way to move an edge: the keyboard focus shows the grips, the pointer drags them,
  as in CR-589.
- The cases where CR-617 keeps a full render.
- Any change to the format of the markers or of the thread block.
- The writing skill: no rendered syntax changes.

## Requirements (`requirements/`)

The ids below are looked up in `requirements/id-mapping-2026-12.csv` before any edit.

- New SwRS (`okfreq new … --lifecycle proposed`, in the review scope, under
  `StRS-MDOKFSTUDIO-REVIEW-003`): one for the grips of a text thread (which threads, when they show,
  limits, release, cancel, refusal), one for the host's move of the two markers (what moves, what stays
  byte for byte, one undo step, refusals).
- Changed: `SwRS-MDOKFSTUDIO-REVIEW-243` (the retarget message also takes a text target) and `-257`
  (a moved marker is applied without a render).
- Read again, and corrected where they say otherwise: `-226` (placement), `-228` (undo), `-230`
  (hidden comments), `-241` (its grips are those of code targets).
- `StRS-MDOKFSTUDIO-REVIEW-003` is `approved` and already says that the reviewer moves the target of a
  thread, in one undo step. Its text is not changed. If the rework leaves it without that sentence, the
  Driver asks: an approved requirement changes only with the owner's recorded agreement.
- Code and tests carry `@implements_req` and `@tests_req`; then `just requirements-update` and a dated
  entry in `requirements/tiers/log.md`.

## Documentation, glossary, changelog

- `docs/user/review-comments.md`, "Move or set the passage": the grips of a comment on text, when they
  show, their limits. Two sentences are corrected: the one that says a thread "whose markers stand
  inside a line of text" takes no target, and the one that says the markers stay as they are.
- `.agents/glossary/common.md`, "Grip": the grips of a text thread.
- `CHANGELOG.md`, `## Unreleased`: one `feat:` line.

## Evidence

Each new test of a behaviour fails on the code before the change.

| # | What | Proof |
| --- | --- | --- |
| 1 | When grips show (Q1, S1) | Page test: none at rest; two on hover of any mark of the highlight; still there with the pointer on a grip; gone when it leaves; two while the popover is open; two with the keyboard focus, gone when it leaves, and none from the focus a mouse click left; none when comments are hidden or the preview is read-only. The block's text content is the same in each state. |
| 2 | Which threads (Q2, S3, S4, S5) | Page and session tests, one case each. Grips: paragraph, heading, table cell, list item, paragraph of a quote, paragraph of a note, a comment that starts at the first character of a paragraph, markers on their own lines around one paragraph and around one heading. No text grips: a thread over two blocks or two list items, markers on their own lines around a list, a thread of a `.comments.json` file, an orphan, an image, a diagram, a code block. `test/page/modules/codeRetarget.test.ts` stays green with no assertion weakened. |
| 3 | Limits (Q3) | Page test, one case for each row of the table in "During the drag", for both edges, with no alert and no swap. |
| 4 | One message (Q4) | Page test: none during the drag, one on release, none on Escape or on a release at the start. |
| 5 | A refusal (S2) | Page test, for a refusal and for the 15 second timeout, with the popover open and closed: the highlight goes back, and the thread's popover is open with the alert. |
| 6 | The host's write | Core tests of the new planner and cases in `test/session/retargetComments.test.ts`: each edge moved both ways, in a paragraph, a heading, a cell and a list item; an edge dropped in inline code, bold text and a link; a start dropped on the first character; markers on their own lines moved into the text; another thread in the same block. Each compares the whole source after the write and the rendered page without comments. One undo gives back the former source exactly. |
| 7 | Refusals (S5) | Session test, one case for each row of the refusal table, with a passage that only markers around the whole block could hold, and a forged message for another block. The document is unchanged. |
| 8 | No full render (S6) | `test/session/threadChangeSession.test.ts`: **0** renders for a moved start and a moved end, in a paragraph, a heading and a cell, and from markers on their own lines, with and without a `conf.py` that enables extensions. |
| 9 | The same page as a full render | `test/page/threadChangeInChromium.test.ts` and the web host's equality test that CR-617 uses (`test/host-web/editEqualityInChromium.test.ts`): the cases of line 8, plus one in a list item. Each states its expected path, in place or render, and fails when the other one was taken. |
| 10 | Protocol and mode | `test/core/protocol/pageToHost.test.ts` and `test/session/modeGate.test.ts` with the text target, valid and not valid. |
| 11 | A real window | A new real input scenario beside `scenarioCommentRetarget` (`test/integration/realInput/codeRetarget.ts`), registered in `run.ts` and `test/shared/realInputNames.ts`: hover, drag the end grip with the mouse, the markers move in the open document; one undo gives back the former text exactly. |
| 12 | The look | Visual scenarios, light and dark, of a text thread with its grips, in a paragraph and in a cell. The existing reference images do not change. |
| 13 | Documents | `docs/user/review-comments.md`, the glossary and the changelog read at the head under test. |
| 14 | Gates | `just check`, `just requirements-lint`, `just preflight`, and the heavy CI jobs on the branch: `gh workflow run ci.yml --ref <branch> -f heavy=true`. |

Images kept as evidence show no username and no home folder.

## Questions for the Chief of Staff

1. **A refusal while another thread's popover holds a typed reply (S2).** A drag from hover does not
   close the popover of another thread. Opening the refused thread's popover in its place would lose
   the typed reply; today the page asks "Discard this reply?" before it switches threads
   (`SwRS-MDOKFSTUDIO-REVIEW-218`). Proposal: keep the popover with the typed reply, put the highlight
   back, and show the alert when the reviewer next opens the refused thread. Without a typed reply, the
   refused thread's popover takes the place of the other one.
