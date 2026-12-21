# Let a comment's start grip return to the start of its block

Short name: `edge-to-block-start`. Destination: running batch batch-16. Priority: P1.

## Goal

A reader who drags the start grip of a comment on text can bring it back to the first character of the block,
as to any other character. Today, in several kinds of block, the drop is refused with "The comment cannot be
placed here." After the move the grips are still there, so the edge can be moved again.

## Reproduction

### What was run

`planTextMove` (`src/core/comments/inFileTextMove.ts`) was run from the source of `main` at `66d7ea18`, on a
thread that holds "beta gamma" in "Alpha beta gamma delta". The start edge was moved to "Alpha", then, from the
same thread, the end edge to the end of "delta". Each case ran once with LF and once with CRLF: same results.

Not done: a real Studio window, a drag on the page, the end edge dragged back towards the first character, and
code blocks (their grips use other code, `src/page/modules/codeRetarget.ts`). The first round does the first two
before it changes code (see "Evidence").

### Result

**The end edge was accepted at the last character in every case.** Only the start edge fails.

| Block | Start edge to the first character |
| --- | --- |
| Paragraph, heading, list item, table cell, first paragraph of a quote, titled admonition or dropdown | Accepted |
| Untitled admonition (`:::{note}`), with or without an option line, colon or backtick fence | **Refused** |
| GitHub alert (`> [!NOTE]`) | **Refused** |
| Task list item (`- [ ] `) | **Refused** |
| Paragraph right under a target line (`(tgt)=`) | **Refused** |
| Footnote definition (`[^1]: `) | **Refused** |
| First cell of a `list-table` | **Refused** |
| First paragraph of a tab | **Refused** |
| In a quote, a paragraph after a table, raw HTML or display math; a list item after an item that is a rule (`***`) | **Refused** |
| Second paragraph of a quote | Accepted, **but the grips then disappear** |

A plain paragraph is not refused here. The block the owner saw is not known (question 2).

### Cause

- **The refusal.** Every refusal above comes from one check in `planTextMove`: the text between the place of the
  start marker and the first character must match `START_LEAD`, a list of characters (spaces, `>`, `#`, list
  marks...). An opening line, `[!NOTE]`, `[ ]`, `(tgt)=` or `[^1]:` does not match. In all these cases
  `planNewThread` had already accepted the place: a **new** comment on the same words is not refused.
- **The lost grips.** `textBetween` (`src/core/comments/inFileSource.ts`) skips only blanks after the start
  marker. In the second paragraph of a quote it stops on `>`, finds no text block, and the thread is no longer a
  text thread (`retarget`).
- **Removing the check is not a fix.** With it bypassed in memory, the untitled admonition, the `list-table`, the
  tab and the "after a table, raw HTML, math or rule" cases moved but lost their grips.

## What changes

### 1. The check of a moved start (`src/core/comments/inFileTextMove.ts`)

- The check asks whether the marker's place takes in **text of another block**, not which characters are there.
- Accepted as the block's own lead: the opening line of an untitled directive and its option lines, the alert's
  `[!NOTE]` line, a task box, a target line, a footnote label, the opening of a `list-table` without a title, and
  the marks accepted today.
- Still refused with "The comment cannot be placed here.": an empty passage, crossed edges, a passage in another
  block or outside the document.
- A place that takes in another block's text, or text of the same block beyond the dragged passage: question 1.
- Footnote definition: today the end marker also widens, to the end of the footnote (" delta" joins the passage).
  The start move is accepted only if the end stays where it was. If no such place exists, question 1 applies.

### 2. The grips after the move (`src/core/comments/inFileSource.ts`)

- `textBetween` skips the same leads, so every accepted move leaves a text thread with both grips. This includes
  the second paragraph of a quote.
- The check and `textBetween` share one definition of a lead.
- A thread whose passage really covers two blocks still has no grips.

### 3. The page

- The highlight after the move is the one a new comment on the same words gets. No page change is planned.
- If the real window shows a refusal that the planner does not give, its cause in
  `src/page/modules/textRetarget.ts` is part of this change. The driver reports it first.
- The page is updated in place when `classifyMove` (`src/core/comments/threadMoveChange.ts`) proves it, and
  rendered again otherwise, as today. With the check bypassed, all the refused cases needed a render. A task
  item is a list item, which `SwRS-MDOKFSTUDIO-REVIEW-083` S3 says is not rendered again: extend `classifyMove`
  for it, or state the exception in S3.

### 4. Requirement and documents

- `SwRS-MDOKFSTUDIO-REVIEW-083`: a new scenario for an edge moved to the first and to the last character, with the
  kinds of block above and the grips kept; S2 states the refusals that remain. Then `just requirements-update`
  and a dated entry in `requirements/tiers/log.md`.
- `docs/user/review-comments.md` (about line 283, "A comment on text"): the first and last characters of the block
  can be reached, and what is still refused.

## What does not change

- The thread block, its messages and the other threads. One undo step restores the file.
- The place of a new comment, the message texts and the grips of code blocks and pictures.
- No setting, command, message or card is added.

## Order with the other change of batch-16

"Place a first-word comment inside its own admonition or card" (`nested-first-word`) changes where
`planNewThread` puts the start marker of a first word, for admonitions and cards. `planTextMove` uses that
placer. If that change is merged first, the untitled admonition may need less here, but the other blocks still need
this one. Whichever comes second re-runs the table above on its rebased branch and corrects the expected sources.

## Out of scope

- A new place for the start marker: `src/core/comments/inFilePlacement.ts` belongs to `nested-first-word`.
- Text in a directive's title or argument, which has no grips today.
- Moving an edge into another block.

## Evidence

1. **Reproduction first.** In `test/core/comments/inFileTextMove.test.ts`, one case per row of the table, LF and
   CRLF, start edge to the first character and end edge to the last. The refused rows and the lost grips are shown
   failing on the code before the fix.
2. **Each accepted move**, in the same test: the thread is still `retarget: "text"`, the thread block and a second
   thread are unchanged, the page is unchanged apart from the markers, a move back is accepted, and undo gives the
   former source exactly.
3. **Real Studio window, before and after.** Drag the start grip to the first character and the end grip to the last
   in a paragraph, list item, task item, table cell, heading, untitled admonition, alert, quote and code block.
   Report for each the message, the saved source and the highlighted text. No image shows the username or the
   home folder.
4. **Page test in Chromium.** In `test/page/textGripDragInChromium.test.ts`, a drag to the first character of an
   untitled admonition and of a task item sends that passage.
5. **Refusals kept.** Empty, crossed and other-block passages keep their message in
   `test/session/textRetargetComments.test.ts`. The existing tests that expect a refusal after a table or raw HTML
   in a quote, and after a rule in a list, pass unchanged unless question 1 is answered "accept".
6. **Gates.** `just check` and `just preflight` pass. The real VS Code jobs pass on the branch
   (`gh workflow run ci.yml --ref <branch> -f heavy=true`).

## Questions for the Chief of Staff

1. **What happens when the only place for the start marker takes in other text?** Cases: after a table, raw HTML or
   math in a quote, after a rule in a list, the first paragraph of a tab (the tab labels), and perhaps the
   footnote. The request says the first character works "as any other position", but three existing tests expect a
   refusal for the table, raw HTML and rule cases.
   *Recommendation: keep the refusal there.* Accepting would highlight text the reader did not select, and the grips
   would disappear, leaving only undo. The cost: the owner still sees the message in these blocks.
2. **In which kind of block did the owner see the refusal?** If it was a plain paragraph, a list item or a table
   cell, the cause is not the one found here, and the real window must find it before the fix starts.
3. **Does this change come after `nested-first-word`?** *Recommendation: yes*, stacked on it, because it uses the
   placer that change modifies.
