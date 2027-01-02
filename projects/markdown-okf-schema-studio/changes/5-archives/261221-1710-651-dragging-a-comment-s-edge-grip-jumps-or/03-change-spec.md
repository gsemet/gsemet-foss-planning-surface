# Make a drag of a comment's edge grip smooth, without jump or flicker

Short name: `edge-grip-flicker`. Destination: running batch batch-16. Priority: P1.

## Goal

A reader drags the grip at one end of a comment's highlight to move that end. Since 1.18.0 this works, but
the highlight jumps or flickers during the drag. After this change the highlight follows the pointer,
without a jump and without flicker, on the first drag and on later ones, in a plain paragraph, a list, a
table cell, a nested admonition and a code block. What the release saves does not change.

## Reproduction

### What was run

The comment page, built from the sources of `main` at `66d7ea18`, in headless Chromium with the page test helpers
(`test/page/chromiumPage.ts`, `test/page/textGripsPage.ts`). The text was
`Alpha beta gamma delta epsilon zeta eta theta iota kappa.`, with a comment on "beta gamma" (10 characters).
A grip was pressed and moved outwards 24 times, 1 pixel at a time, and the length of the highlight was read after each
move. The drag was then cancelled with Escape and done again.

Not done yet: the reproduction in a real Studio window. The first round does it before it changes
code (see "Evidence").

### Comments on text: the highlight jumps

| Grip | Length of the highlight after each of the 24 moves |
| --- | --- |
| End | 51,10,10,10,10,10,10,12,51,12,51,12,51,12,51,13,51,13,51,13,51,14,51,14 |
| Start | 1,10,1,10,10,10,10,12,1,12,1,12,1,12,13,1,13,1,13,1,13,1,13,14 |

- With the end grip, the highlight jumps to the end of the block (51 characters) and back. With the start grip, it
  shrinks to 1 character and back.
- The numbers are the same in a paragraph, a list item, a table cell and an admonition inside an admonition, and
  the same on the second drag.
- A release during a jump would save the wrong edge, because the release sends the passage shown.

### Code blocks: no jump seen

The end grip of a passage in a Python code block was moved 60 times, 1 pixel at a time. The highlight grew from 6
to 14 characters, one at a time, and never went back. The start grip, a second drag and a real window
were not tried on a code block.

### Cause for comments on text

- `dragTo()` in `src/page/modules/textRetarget.ts` asks the browser which text is under the pointer
  (`caretPositionFromPoint`). The grip is itself under the pointer, so the answer is the grip, which
  `paintGrips()` appends to `document.body`, outside the block.
- `dragTo()` then treats the pointer as outside the block. It takes the end of the block for the end grip, and the
  closest allowed place to the other end for the start grip.
- The grip moves away with the highlight. The next move reads the text correctly and puts the grip back under
  the pointer, and the move after that jumps again.

This was checked: with one style rule added to the page, `pointer-events: none` on the text grips while
`<html>` carries `data-okf-comment-text-dragging`, the same drags give
`10,10,10,10,10,10,10,12,12,…,13,13,…,14` in the four places, for both grips and both drags. The grip of
a code block already has such a rule in `src/core/preview/styles/reviewCommentStyles.ts`
(`html[data-okf-grip-dragging] … ::before`), which fits with the code block not jumping.

### Work done during the 24 moves

These are counts of elements added to the page, not times. No time was measured.

| | Changes of the highlight | `<mark>` elements added | Grip elements added |
| --- | --- | --- | --- |
| Today, end grip | 18 | 18 | 76 |
| Today, start grip | 20 | 28 | 84 |
| With the rule above, either grip | 3 | 3 | 16 |

Each change of the passage also builds the two grips twice: once in `replaceShown`
(`src/page/modules/commentThreads.ts`), once in `dragTo()`.

## What changes

### The drag of a comment on text

- During a drag, the text under the pointer decides the edge. The grip never takes the place of that text.
- The highlight changes only when the pointer reaches another character, and goes to that character.
- The confirmed cause is fixed in `src/core/preview/styles/reviewCommentStyles.ts`, in
  `src/page/modules/textRetarget.ts`, or in both. The rule tested above is the proven lead; another fix is
  allowed when it meets the same evidence.
- If the recording in the real window still shows a flicker once the jump is gone, its cause is found and fixed too.
  The first place to look is the highlight and the grips being rebuilt at each change (`replaceShown`,
  `paintGrips()`, and `updateMarks` in `src/page/modules/commentPlacements.ts`).

### The drag in a code block

- The first round records it in the real window, with both grips and with a second drag.
- If it jumps or flickers there, the cause is found and fixed in `src/page/modules/codeRetarget.ts` or in
  the styles. If it does not, its code stays as it is and the tests below protect it.

### Requirements

- `SwRS-MDOKFSTUDIO-REVIEW-082` (grips of a comment on text): add a scenario that says the highlight follows the
  pointer at every move of a drag, without going to another place in between, on the first drag and on later ones.
  No scenario says this today.
- `SwRS-MDOKFSTUDIO-REVIEW-061` (grips of a code block): S2 already says the highlight follows the pointer. Change
  it only if the fix touches the code block. The new code block test carries its marker.
- Run `just requirements-update` and add a dated entry in `requirements/tiers/log.md`.

## What does not change

- The committed edge: for the same release point, the passage saved is the one under the pointer, with the same limits (the
  block, whole characters, one character short of the other end).
- The undo: one step restores the exact text (`SwRS-MDOKFSTUDIO-REVIEW-083`).
- The thread: its block, its comments and its place in the file.
- A pointer that really leaves the block still takes the edge to the limit of the block, for a comment on text.
- Escape still cancels the drag. A drag still sends nothing before the release.
- The look of the grips, and the resize cursor during a drag.

## Out of scope

- Any new way to move an edge (keyboard, touch, another block).
- The grips that resize an image frame.
- The messages and the choice of what a move may cover.

## Evidence

1. **Real window, before the fix.** The first round records a drag in a real Studio window on `main`, for a comment
   on text and for a code block. The report says what changes from one frame to the next: page rendered again,
   highlight rebuilt, grip moved, selection reset. It confirms or corrects the cause above. No image shows the
   username or the home folder.
2. **Page test, in Chromium.** A new test, next to `test/page/textGripDragInChromium.test.ts`, moves a grip in steps
   of 1 pixel and checks the highlight after **every** move, not only at the end. While the pointer goes one way, the
   edge never goes back and never passes the character under the pointer. It covers:
   - a paragraph, a list item, a table cell, a nested admonition and a code block;
   - the start grip and the end grip;
   - a first drag and a second one.

   The cases on text fail on the code before the fix. The code block cases are expected to pass before and
   after, unless item 1 shows otherwise.
3. **Why the current tests miss it.** `dragGrip` in `test/page/textGripsPage.ts` moves in a few steps and the tests
   read only the final highlight. These tests stay, with their assertions unchanged.
4. **Edge, undo and thread.** The existing tests of the text and code grips pass unchanged, among them the real window scenarios
   `comment-text-retarget` and `comment-retarget` in `test/integration/realInput/`.
5. **Real window, after the fix.** The same recording as in item 1, at the head under test, shows no jump and no
   flicker, on a first and a later drag, in the five places.
6. **Performance.** The report gives the counts of the table above, before and after, for the same 24 moves. A time is
   given only if one was measured.
7. A check that guards a shipped file reads that file at the head under test, not a copy.
8. `just preflight` passes, and the CI is green on the pushed head.

## Questions for the Chief of Staff

1. If the code block does not flicker in the real window either, is a test that protects it enough? This specification
   assumes yes: the request names the code block among the places that must be smooth, but no jump was
   reproduced there.
