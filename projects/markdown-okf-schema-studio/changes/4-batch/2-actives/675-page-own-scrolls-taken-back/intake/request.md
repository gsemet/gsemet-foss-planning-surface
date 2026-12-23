# A scroll the page makes itself in the frame of a height change is taken back (find bar next match)

Follow-up of CR-532 (the reader's scroll is kept after a layout change), ruling 2: out of its scope.
Full text, reproduction and numbers: `4-batch/2-actives/532-scroll-taken-back-after-layout/evidence/inbox-item-page-own-scrolls.md` (and `evidence/step3-page-own-scrolls.cjs`, `.txt` there; they move with the CR to its archive).

At the head of CR-532, a scroll the page itself makes, in the one frame between a height change and the page's settling pass, is still taken back to the stored anchor, and the host gets no report. Seen with the find bar: a document of 150 paragraphs, query "Paragraph 14" (11 matches), page at 200, a paragraph above the reading line hidden (36 px lost), Enter in the next frame asks for the next match, whose `scrollIntoView({ block: "center" })` moves the page to 4834. The pass finds a pending scroll with moved blocks and no reader input (Enter is not a scrolling key), counts it as caused by the layout and goes back: the page rests at 164 and the match ("2 of 11", Paragraph 140) is not in the window. The same Enter with no height change rests at 4871, Paragraph 140 in the window.

The same would apply to the other scrolls the page makes without `programmaticScroll`: block selection, blank lines, structural navigation, edit mode, `pageInput.ts` (`scrollIntoView`), `labelRename.ts` (`window.scrollBy`), the focus and caret scrolls of a comment field or the find input. Only the find bar was run. It needs a height change (image load, comment or properties table opening or closing, a folded section) in the frame just before the action: rare, and not seen in a real VS Code window.

To decide: whether the pass keeps a scroll the page made on purpose (announce it as `programmaticScroll` does for the host's scrolls, or one shared helper for the `scrollIntoView` and `scrollBy` callers), and what it does to a scroll only the layout caused. The mark of the reader's input is `readerInputAt` in `scrollCore.ts`: the place a mark for the page's own scrolls would go.

Also noted by CR-532's PR: rule (a) of the spec was kept on an unmeasured case (smooth wheel or touch cannot be measured headless; (b) shifts 0.4 px against 36 px for (a)); the maintainer may prefer (b).
