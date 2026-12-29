# CR-746 investigation
Smallest change: (1) in front of a rule, a shorter box for Delete block and both arrows (`top` unchanged, `height: 0.8em`);
(2) one "end of the paragraph" insert point in `editActionHelpers.ts`, not used by `insertToc`; (3) delete 4 lines of `openFigureEditor`.
Questions for the user: open: none (Q1-Q6 are answered in `02-answers.md`).
Risks:
- Shorten the button, do not move it up (a transparent button over the block above deletes it)
- `:has(+ hr)` alone misses a labelled rule
- The largest zoom shows no overlap for a paragraph, even on the base
- `insertToc` shares `insertBlockAt`
- "Paragraph" must be told from raw source text
- Three existing assertions change, the specification names one

## Files and entry points

Code base: the branch head holds CR-709. `191779a8` (the specification's base) is not its ancestor, but the files below do not differ from it.

Rule button
- `src/core/preview/styles/editModeStyles.ts`: `.sphinx-preview-insert-point button` (`top: -0.8em`, `height: 1.4em`, `font-size: 0.9em`, transparent but clickable), `MOVE_BUTTONS_CSS`, `DELETE_BLOCK_BUTTON_CSS`.
- `src/page/features/blockMoves.ts` `addMoveButtons`: builds the arrows and the delete button, knows the next block (`move.next`).
- `src/page/features/insertPoints.ts`: the bar goes right after the block above; it is rebuilt when `move.next` changes.
- `src/core/preview/styles/contentBlockStyles.ts` `hr` (12px padding, margin `2em - 12px`): unchanged.
- Recommended form: `addMoveButtons` sets an attribute on the point when `move.next?.tagName === "HR"`; CSS keyed on it gives the three buttons `height: 0.8em`. Width stays 1.4em (`blockReq.requirements.test.ts` computes the `left` values from it). No `:hover` with `+` or `~`.

Sample insertion
- `src/page/modules/editActionHelpers.ts`: `insertBlockAfterSelection`, `insertBlockAt` (near duplicates; both compute `at = selectionEnd`).
- Callers: `blockEditActions.ts` (`insertToc`, details, admonition, definition list, math, figure, dropdown, vegaLite, vega, mermaid, tabs, plantuml), `cardGridDirectives.ts`, `tableEditActions.ts` (after `afterTable`).
- With a selection, the wrapping actions return their own edit and never reach the helpers (read in the code), so the change can live in the helpers.
- `/` menu (`editPalette.ts` `runMenuEntry`): applies the action to the text without the query and writes one replacement from the query to the edit. No change needed.
- Reuse: `interruptsParagraph` (`src/core/syntax/blockQuoteRange.ts`, private today), `blockQuoteAround`, `advanceFence` (`markdownSyntax.ts`).

Dead branch
- `src/page/features/editorChrome.ts` `openFigureEditor`: remove `if (state.activeBlockEdit.target === figure) { ... return; }`. Only caller: `src/page/runtime.ts` `open:`. `openFigurePanel` stays in use.

Requirements and documents
- EDIT-134 (S1, verification notes, `implemented_in_files`), EDIT-094, 096, 097, 098, 104, 125, 126, 131, DIAG-005, TABLE-015 (S3), TABLE-017, TABLE-018, StRS-TABLE-008; `just requirements-update`; `requirements/tiers/log.md`; two `fix:` lines in `CHANGELOG.md`.

## Risks

### Shorten the button, do not move it up
The gap between the block above and the rule's zone is smaller than the button (16px against 17.6px at 14px text). Moving the box up reaches into the block above, where a transparent button takes the click and deletes that block.
- `top: -0.8em; height: 0.8em` (button em): the bottom sits on the insert point, which is never below the rule's box, and the top is where it is today. Cost: 10px high at 14px, 7px at 70 %; C10 must look at the `×`.
- A taller variant (`top: -1.1em; height: 1.1em`, 14px) reaches about 4px higher, into a list or a small heading above.
- The `+` stays round and 1.4em: it is outside the column. The three others are even among themselves (Q1).

Values derived from the button's size: `left: -0.2em / 1.2em / 2.6em` and the move status `left: 4.2em` come from the width (unchanged); the status `top: -0.9em` does not depend on the height in CSS. No page code measures these buttons (`insertHover.ts` reads no box). `capture_delete_block_bar.py` checks only the horizontal gap.

The move status (6 s after a refused move) also overlaps the rule's zone right of the buttons. Not a button, outside the specification.

### `:has(+ hr)` alone misses a labelled rule
The bar is not always the rule's direct previous sibling: a `(label)=` before the rule gives a zero-height `.okf-anchor-row` between them, and blank-line blocks are also placed after the bar. The page mark from `move.next` covers these; it also follows the file's stated preference for page marks over sibling selectors (`insertHover.ts`). Worth one case in C2: a labelled rule.

### Zoom (computed from the CSS, not measured)
Zoom runs from 70 % to 200 %. Overlap below a paragraph: about 5.3px at 70 % (9.8px text), 5.5px at 100 %, none at 200 %. C2 "at the largest zoom" therefore passes on the base for a paragraph. Add 70 % to C2.

### `insertToc` shares `insertBlockAt`
It passes the end of the caret's line. If the paragraph rule sits inside `insertBlockAt`, the table of contents moves too, against Q5. Give it a path that takes the offset as it is.

### "Paragraph" must be told from raw source text
The editor holds one block's source. What must not count as a paragraph, or end one:
- list items and their continuation or lazy lines, quotes and lazy lines, fences, indented code (Q4: unchanged);
- `:::{...}` openers, closers and their `:key:` option lines, `$$` blocks, HTML blocks, pipe tables (also one glued under a text line), footnote and reference definitions, a definition list term;
- setext headings: `interruptsParagraph` reads `---` as a thematic break, so text plus `---` or `===` would be cut into paragraph and rule. The sample goes after the underline.
- ATX heading with the caret mid line: the sample goes after the heading (Q4).
- A paragraph inside a ```` ```{note} ```` backtick directive looks like fenced code to fence tracking and would stay split, unlike the same in `:::{note}`. The Coder picks and the tests state it.

A new inbox item for list, quote and code (Q4) is still to file.

### Existing assertions
`test/page/modules/editActions.test.ts` has three that assert the old place (read, not run):
- "a table in the middle of a paragraph splits it onto its own lines" (`"one two"`, TABLE-015 S3);
- "htmlTable outside a pipe table inserts a new 2 x 2 table": `endsWith("</table>\n\n two")` (TABLE-018 S5);
- "htmlTable with a paragraph that only contains a pipe": `startsWith("a | b\n\n<table>")`, caret at the end of the first of two lines, so the table now goes after `plain`.

The pull request says why for each. Other tests of these actions that I read put the caret at an end, on empty text or use a selection.

## Questions for the user

open: none.

## Evidence plan

Kind: a layout fix (click zone), a text editing fix, a removal of unreachable code.

| Change | Before and after | How |
| --- | --- | --- |
| Click above a rule | C1, C2 fail on the base, pass after; C3, C4 pass on both (C3 box compared in front of a paragraph) | `test/page/blockEditorInChromium.test.ts`, run with `STUDIO_REQUIRE_CHROMIUM=1` (without it the test skips) |
| Look of the bar | Light and dark capture, bar of the paragraph above a rule (C10) | No visual scenario shows it. Add one light and one dark scenario with `deleteBlockBarChecks: "bar"` to `test/visual/deleteBlockBarScenarios.ts`, on a new fixture with two paragraphs then `---` (the check reads the second paragraph). The Verifier runs only these, at base (scenario and fixture copied to the detached base) and head |
| Sample after the paragraph | C5, C6, C8 fail on the base, pass after; C7 passes on both | `test/page/modules/`; in the PR, one source text before and after `one t\|wo` |
| Dead branch | Nothing to see | T32 tests of `test/page/runtimePaletteActions.test.ts` pass unchanged |

Cannot be shown: the clickable area of a transparent button in a picture (C1 and C2 carry it); a real VS Code window (those jobs run on `main` only; the built page in Chromium stands in).
