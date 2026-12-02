# A scroll the page makes itself in the frame of a height change is taken back (find bar next match)

Text of the inbox item asked by ruling 2 of CR-532. Not filed: the Chief of Staff files it.

## What was seen

At the head of CR-532 (the reader's scroll is now kept), a scroll made by the page itself, in the one
frame between a height change and the page's settling pass, is still taken back to the stored anchor, and
the host gets no report. The run uses the find bar: the query "Paragraph 14" has 11 matches, the page is
at 200, a paragraph above the reading line is hidden (36 px lost), and in the next frame Enter asks for
the next match, whose `scrollIntoView({ block: "center" })` moves the page to 4834. The pass then finds a
pending scroll with moved blocks and no reader input (Enter is not a scrolling key), counts the scroll as
caused by the layout and goes back to the anchor: the page rests at 164, and the match ("2 of 11",
Paragraph 140) is not in the window. The same Enter with no height change rests at 4871 with Paragraph 140
in the window.

The same would apply to the other scrolls the page makes without `programmaticScroll`: block selection,
blank lines, structural navigation, edit mode, `pageInput.ts` (`scrollIntoView`), `labelRename.ts`
(`window.scrollBy`) and the focus and caret scrolls of a comment field or the find input. Only the find
bar was run.

It needs a height change (an image load, a comment or a properties table that opens or closes, a folded
section) in the frame just before the action, so it is rare, and like the reader's case it has not been
seen in a real VS Code window.

## How to reproduce

From the worktree of CR-532 after `npm run compile` (Chromium installed by `just dev`):

```
fnm exec -- node --import ./scripts/register-myst-patches.mjs <CR folder>/evidence/step3-page-own-scrolls.cjs
```

The script builds the real preview of a 150-paragraph document, opens the find bar (Ctrl+F), types the
query, scrolls to 200, hides the last paragraph above the window in an animation frame callback, holds the
main thread for 400 ms from a zero-delay timer after the layout frame, and presses Enter while it is held.
It also runs the control with no height change.

## Result of the run

`evidence/step3-page-own-scrolls.txt` of CR-532, last lines:

```
control (no height change):  key Enter@200 scroll@4871                          rests at 4871, Paragraph 140 in the window
height change in the frame:  layout@200+1p hold-end@200+1p key Enter@200+1p
                             scroll@4834+1p pass@4834 scroll@164                rests at 164, Paragraph 4 to 20 in the window
```

## What to decide

Whether the pass should keep a scroll the page made on purpose (announce it, as `programmaticScroll` does
for the host's scrolls, or give `scrollIntoView` and `scrollBy` callers one shared helper), and what it
does to a scroll that only the layout caused. Out of scope of CR-532 (ruling 2); the code that marks the
reader's input (`readerInputAt` in `scrollCore.ts`) is the place such a mark would be added.
