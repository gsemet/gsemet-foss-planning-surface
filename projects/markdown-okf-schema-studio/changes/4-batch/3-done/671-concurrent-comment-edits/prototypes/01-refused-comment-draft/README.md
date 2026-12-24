# Mock 01: what a refused comment does with the typed draft

`index.html` shows one situation, a passage rewritten by someone else while the writer typed, with
three variants (switch at the top, "next step" at the bottom):

- A: the box says why and offers "Select again"; it folds, and the next Comment opens with the draft.
- B: the box stays open; selecting text in the page changes its target.
- C: the box offers "Copy text"; the writer starts over and pastes.

The box follows the rules of `src/core/preview/styles/reviewCommentStyles.ts` with VS Code dark
colours. Not real: the document, the selection (it is painted), Save and Cancel. The messages are in
French for the grill; the product's messages are in English.
