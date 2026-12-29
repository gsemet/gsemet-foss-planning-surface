# Fix three editing gaps: rule button, sample insertion, dead branch

Source: `intake/request.md`. The folder has no `01-intent.md` and no `02-answers.md`: the decisions below are the three of the request.

## Goal

- A click just above a horizontal rule opens the rule, and no longer deletes the block above it.
- A palette button that inserts a sample block leaves the paragraph that holds the caret whole.
- The figure editor has no code that nothing can reach.

## Base

Code read at `191779a8`, the head of CR-709 (PR 871, open). This change starts from `main` once PR 871 is merged: CR-709 rewrites the three requirements and the tests named here.

## Decisions

| | Decision | By |
| --- | --- | --- |
| D1 | Narrow the button, so that it no longer reaches the neighbour block (the rule) | Owner, 2026-12-29 |
| D2 | With the caret in the middle of a paragraph, insert the sample after the paragraph. A selection still becomes the content of the block | Owner, 2026-12-29 |
| D3 | Remove the unreachable branch of `openFigureEditor` | Chief of Staff |

## 1. The button above a horizontal rule (SwRS-MDOKFSTUDIO-EDIT-134)

### Today

The rule takes clicks up to 12 px above and below its line. The insert point between the block above and the rule carries four round buttons, which take clicks even while they are transparent. They reach down into the top of that zone.

Measured on the real preview page in Chromium, 14 px text, at the left edge of the column (x = 0 is the left edge of the rule, heights are relative to its line):

| Button | x, in px | Bottom edge | Overlap with the rule |
| --- | --- | --- | --- |
| Insert a block here | -20 to -2.5 | -7 | none, it is outside the column |
| Move the block above up | -2.5 to 15 | -7 | 5.5 px high |
| Move the block above down | 15 to 33 | -7 | 5.5 px high |
| Delete block | 33 to 50 | -7 | 5.5 px high |

- These figures are for a paragraph or a list above the rule. For a code block or a heading the bottom edge is about -8, so the overlap is about 4 px.
- The gap between the block above and the rule's zone is 16 px high. A button is 17.6 px high.
- The buttons of the insert point below the rule start 18 px under its line and do not reach the zone.

So 10 px above the line, the click deletes the block above only between about 34 and 49 px from the edge. Nearer the edge it lands on a move arrow. The request names only the delete button: see Q1.

### Change

- In front of a horizontal rule, the box of the **Delete block** button ends at or above the top of the rule's zone. A click there opens the rule's editor.
- The button stays usable: it shows its `×`, touches the down arrow and deletes the block above, as SwRS-MDOKFSTUDIO-EDIT-048 S2 says.
- The rule keeps its 12 px of padding and the page spacing does not change (EDIT-134 S2).
- In front of any other block, the bar does not change.

Place: `DELETE_BLOCK_BUTTON_CSS` in `src/core/preview/styles/editModeStyles.ts`. The way is the Coder's choice, with one limit: no selector with `:hover` followed by `+` or `~`, which `test/core/preview/blockReq.requirements.test.ts` refuses.

### Requirement

EDIT-134 S1 says that a click 10 px above the line opens the rule. It gains the left edge of the column, and its verification notes name the new test.

## 2. A sample goes after the paragraph (SwRS-MDOKFSTUDIO-EDIT-094 and its siblings)

### Today

`insertBlockAfterSelection` and `insertBlockAt` in `src/page/modules/editActionHelpers.ts` insert at the end of the selection. With `one t|wo` (the caret is `|`), Collapsible gives `one t`, the block, then `wo`.

### Change

With no selection and the caret inside a paragraph, the sample goes after the last line of that paragraph.

| Caret | Result |
| --- | --- |
| In the middle of a one-line paragraph | The paragraph is unchanged, then a blank line, then the sample |
| In any line of a paragraph of several lines | The sample goes after its last line, not after the caret's line |
| In a paragraph directly followed by another block with no blank line (a list, a fence, a quote, a heading) | The sample goes between the two, never inside the second one |
| At the end of a paragraph, on a blank line, or in an empty text | As today |
| Inside a table, for the table actions | After the table, as today |

- Blank lines around the sample are completed and not doubled, as today.
- The same words of the sample are selected, or the caret is at the same place in it, as today.
- It stays one edit, so one Undo takes it back.
- With a selection, the actions that wrap it (Collapsible, Admonition, Dropdown, Definition list, Math block, Figure) do not change.
- The `/` menu runs the same actions, so it gives the same result once its query is removed.

### Actions covered

| Action | Function | Requirement |
| --- | --- | --- |
| Collapsible | `insertDetails` | EDIT-094 |
| Admonition, Dropdown | `insertAdmonition`, `insertDropdown` | EDIT-096 |
| Definition list | `insertDefinitionList` | EDIT-097 |
| Math, display and aligned | `insertMath` | EDIT-098 |
| Figure | `insertFigure` | EDIT-104 |
| Card, Grid | `cardEdit`, `gridEdit` in `cardGridDirectives.ts` | EDIT-125, EDIT-126 |
| Vega-Lite, Vega, Content tabs, PlantUML | `insertVegaLite`, `insertVega`, `insertTabs`, `insertPlantUml` | EDIT-131 |
| Mermaid | `insertMermaid` | DIAG-005 |
| Table, HTML table, Table with caption: waits for Q2 | `insertTable`, `htmlTable`, `tableCaption` in `tableEditActions.ts` | TABLE-015, TABLE-018, TABLE-017 |

Functions with no file named are in `src/page/modules/blockEditActions.ts`. The table actions call the same two helpers, so a fix inside the helpers changes them too.

`insertToc` also calls `insertBlockAt`, with the end of the caret's line. Its result must not change: see Q5.

### Requirements

- EDIT-094 S1: the GIVEN becomes "the caret in a paragraph", in the middle or at the end.
- The other requirements of the table say, for no selection, that the block goes after the paragraph that holds the caret. "After the selection" goes where it is no longer true.

## 3. The unreachable branch (SwRS-MDOKFSTUDIO-EDIT-137)

In `openFigureEditor` (`src/page/features/editorChrome.ts`), remove the block `if (state.activeBlockEdit.target === figure) { … return; }`. It opens the form when the figure is already being edited. The Edit figure button, the only caller, is hidden while that editor is open.

The rest of the function stays: the return while an editor is finishing or a cell is edited, and the save of another block's open editor. What the user sees does not change. EDIT-137 already says that the button is hidden, so its text does not change.

## Tests, requirements and documents

- New tests carry `@tests_req` for the scenario they check.
- `test/page/modules/editActions.test.ts`, "a table in the middle of a paragraph splits it onto its own lines", asserts the opposite of D2. If Q2 is yes, its assertion changes, and the pull request says why.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, Unreleased: one `fix:` line for the rule and one for the sample. None for the dead branch.
- The writing skill does not change: no rendered syntax changes.

## Out of scope

- The insert bar in front of blocks other than a rule.
- Actions that insert no sample block: Footnote, inline Math, Image, Alert, the lists and the checkboxes.
- An image pasted in the middle of a line, which splits the line by its own rule (SwRS-MDOKFSTUDIO-EDIT-111 S4).
- The content of the samples.

## Evidence

- **C1**: `test/page/blockEditorInChromium.test.ts`, on the built page with edit mode on: 10 px above the rule's line, at the x of the centre of the Delete block button, a real click posts `previewEditOpen` for the rule's line and no `previewBlocksDelete`. It fails on the base.
- **C2**: same file: the bottom of the Delete block button is at or above the top of the rule's box, with a paragraph, a list, a code block and a heading above the rule, at the default zoom and at the largest zoom.
- **C3**: same file: a click on the centre of that button still posts `previewBlocksDelete` for the block above, and the button still touches the down arrow. In front of a paragraph, the button's box is the same as on the base.
- **C4**: the spacing test of EDIT-134 S2 passes with its assertions unchanged.
- **C5**: `test/page/modules/`: for every action covered, with the caret in the middle of a one-line paragraph that has a block after it, the paragraph is unchanged and the sample follows it, set apart by one blank line on each side, with the expected words selected. It fails on the base for each action.
- **C6**: same folder: every other row of the caret table of section 2, for one action per helper (`insertBlockAfterSelection` and `insertBlockAt`).
- **C7**: the existing tests of these actions with a selection pass with their assertions unchanged.
- **C8**: the `/` menu, with the query typed in the middle of a paragraph: the query is gone, the paragraph is whole, the sample follows it, and one replacement is written.
- **C9**: the branch is gone from `openFigureEditor`, and the T32 tests of `test/page/runtimePaletteActions.test.ts` pass unchanged, with the one that checks that the button is hidden while the figure's editor is open.
- **C10**: a capture of the insert bar above a rule, before and after, light and dark theme, shows the `×` whole and readable.
- **C11**: `just check` passes, and the pull request CI is green at the same commit.

## Questions for the Chief of Staff

- **Q1**: Are the two move arrows narrowed too in front of a rule? At the left edge itself, the click lands on Move up or Move down and moves the block above. With the delete button alone, EDIT-134 S1 stays false on the first 33 px. Recommended: yes, the same height for the three, so that the bar stays even.
- **Q2**: Do the three table actions follow D2? SwRS-MDOKFSTUDIO-TABLE-015 S3 states today, with a test, that the paragraph is split around the table. Recommended: yes. TABLE-015 S3 and its test then change, and the use case StRS-MDOKFSTUDIO-TABLE-008 (`proposed`) says "after the paragraph".
- **Q3**: With text selected inside a paragraph, the actions that do not wrap it (Mermaid, Vega-Lite, Vega, Content tabs, PlantUML, Card, Grid and the tables) insert at the end of the selection, so they split the paragraph too. Does the block go after the paragraph, with the selected text left as it is? Recommended: yes.
- **Q4**: What happens with the caret in the middle of something other than a paragraph? Today a heading, a list item, a quote and a code block are split. Recommended: the sample goes after a heading, and the others stay as they are, with an inbox item.
- **Q5**: Horizontal rule, Table of contents and an empty Code block go after the caret's line, so they split a paragraph of several lines. SwRS-MDOKFSTUDIO-EDIT-082 S3 states it for the rule. Recommended: no change here, as they insert no sample.
- **Q6**: With the caret before the first character of a paragraph, the sample goes above it today and splits nothing. Recommended: keep.
