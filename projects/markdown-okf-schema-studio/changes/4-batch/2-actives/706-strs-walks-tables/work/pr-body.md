## Summary

The published requirements site showed no test under "Tested by" for any path of the eight table use cases, and no real-window test under "Accepted by" for most of them. This adds a walk that goes through every step of each path, in a simulated workspace and in real VS Code, so the site tells the truth about what is proven. The table requirement scenarios that no test marked are now tested too.

## Deliverables

| Table use case paths (12) | Before | After |
| --- | --- | --- |
| with a test under "Tested by" | 0 | 12 |
| with a test under "Accepted by" | 4 | 12 |
| Table requirement scenarios with no test | 70 | 0 |

```mermaid
flowchart LR
  W[walk: real clicks, keys and drags] --> B[built page in Chromium]
  B --> H[real host logic over files in memory]
  A[acceptance: real VS Code] --> E[installed extension]
```

## Changes

- Walks: `test/walks/tables.test.ts` (12 paths) and `test/walks/tableCellLayout.test.ts` (a long cell wraps, a narrow column grows wider, and the arrow keys move between the lines); the walk bench now counts document changes.
- Acceptance: one new test, `test/integration/acceptance/table-editing.acceptance.ts` (a pipe table to a list-table and back), and steps added to existing real-window tests so that they walk their whole path.
- CI: `table-editing` joins the acceptance matrix, and the comment on the acceptance time limits (unchanged: 5 minutes for the job, 3 for the test step) now records its measures.
- Requirements: missing scenario tests added, markers that named the wrong scenario corrected, verification notes and testing documentation updated. One case of one scenario is removed from its text: a host file dialog opened from the table cell bar, because no action there opens one.
- Two requirement rows are corrected to what the product does: an emptied cell of a compact table keeps its width, and a row can get shorter when its edited column grows wider. Each has a test.
- Four tests are renamed to say what they now check.

## Impacts

No visual change: only tests, CI wiring, requirements and documentation change; nothing under `src/`.

## Blast radius

Grade: 1. Tests, documentation and one more CI acceptance shard; a plain revert restores the previous state.

## Test plan

- [x] New tests (no product code changes, so each walk was instead shown to fail when its path is broken; the use-case walks are in the table below)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: no user-facing change
- [x] Local gates: `just check` passed on the tree committed as 4d441ba; `npm run test:walks` 45 of 45 on Windows at 4d441ba
- [x] Review: passed on the tree committed as 4d441ba
- [x] CI green at 4d441ba, pull request checks and [the full run with the real VS Code jobs](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52175023034) (one `integration` part was run a second time, after a `stock-coexistence` step that this change does not touch failed once)

Measured at 4d441ba:

| Job | Job time |
| --- | --- |
| acceptance (table-editing) | 54 s |
| acceptance (trust-security) | 105 s |
| acceptance (rendering-core) | 108 s |
| acceptance (lifecycle-sync) | 87 s |
| integration, three parts | 588 s, 527 s, 272 s |
| stress, two parts | 480 s, 589 s |

`visual-3`, which runs the walks, took 263 to 310 s on recent runs of `main` before the workspace walks joined it, and 347 s and 318 s with the table walks.

## Human decisions

- Every declared path gets both a walk and a real-window acceptance; no use case is waived.
- When a requirement row contradicts the product and the behaviour is reasonable, the behaviour is kept and the row corrected.

## Autonomous decisions

- The quoted-table real-window test also types in the GitHub alert cell, which it did not do, so that it walks the whole path.

## Known gaps

- One test marked for the Done and Cancel buttons checks their texts, not the accessible names the requirement states.

## Internal references

Time of each walk in the `visual-3` job of the full run, in ms, by use case path: TABLE-001 S1 3411, S2 1734; TABLE-002 S1 1531, S2 1466; TABLE-003 S1 1412; TABLE-004 S1 1374, S2 1319; TABLE-005 S1 2592, S2 1975; TABLE-006 S1 1409; TABLE-007 S1 1271; TABLE-008 S1 2696; the three cell layout walks 2287, 1508 and 1359.

<details>
<summary>Each walk fails when its path is broken (temporary breaks, not committed)</summary>

| Walk | Temporary break in `src/` | Assertion that failed |
| --- | --- | --- |
| TABLE-001 S1 | `page/features/tableCellEditor.ts`: the input handler no longer autosaves | "the whole table with the typed text, before Enter" |
| TABLE-001 S2 | `page/modules/tableInContainer.ts`: `write` puts a trimmed prefix before the lines | "only the cell qa changed, every prefix kept" |
| TABLE-002 S1 | `page/features/tableRowMove.ts`: `moveByKey` moves a row by 0 | "the row one place higher" |
| TABLE-002 S2 | `page/features/tableRowMove.ts`: `columnChordStep` ignores ArrowLeft | "the column one place to the left" |
| TABLE-003 S1 | `page/features/tableCellEditor.ts`: ArrowRight never goes to the next cell | "the editor in row 1, column 2 with 1" |
| TABLE-004 S1 | `page/features/tableCellEditor.ts`: Row below inserts before the row | "an empty row after the first one" |
| TABLE-004 S2 | `page/features/tableCellEditor.ts`: Row − deletes the row above the selected one | "the table without the selected row" |
| TABLE-005 S1 | `page/modules/tableConversion.ts`: `gridToPipe` writes a four-dash delimiter | "the document is the first one, byte for byte" |
| TABLE-005 S2 | `page/features/tableCellEditor.ts`: a bar button takes the cell text of the opening, not the typed one | "the document to hold the list-table with the typed text" |
| TABLE-006 S1 | `page/modules/markdownTable.ts`: a rewritten cell keeps one trailing space only | "only the line of second changed, its padding kept" |
| TABLE-007 S1 | `page/features/tableCellEditor.ts`: the cell formatting group writes `__` for `**` | "the cell text in two asterisks" (it was `__red__`) |
| TABLE-008 S1 | `page/modules/tableEditActions.ts`: `alignColumn` drops the right colon for center | "only the delimiter cell of the caret's column changed" |

</details>

<details>
<summary>The 70 scenarios that had no test</summary>

"marked": only the marker was added to an existing test. "completed": the test gained assertions or steps. "written": a new test.

| SwRS-MDOKFSTUDIO-TABLE | Test |
| --- | --- |
| 001#S2 | written: `with edit mode off a click on a table cell opens no cell editor` (test/page/runtimeTableCellSession.test.ts) |
| 001#S6 | written: `a click opens a table cell with the focus in the field and the caret after its last character` (test/page/runtimeTableCellSession.test.ts) |
| 001#S7 | completed: `the table cell editor has Done and Cancel but no status hint` (test/page/runtimeTableCellEditor.test.ts) |
| 002#S9 | completed: `scenarioRowMoves` (test/integration/tableMoves.ts) |
| 003#S2 | marked: `frontmatter and table editors keep the active cell surface without nested input frames` (test/core/preview/previewStyles.test.ts)<br>written: `the open cell wraps a long text, also one without a space, and the other columns keep their width` (test/walks/tableCellLayout.test.ts) |
| 003#S3 | written: `the open cell wraps a long text, also one without a space, and the other columns keep their width` (test/walks/tableCellLayout.test.ts) |
| 004#S8 | completed: `a column of a table inside a quote moves with the quote prefix kept on every line` (test/page/runtimeTableRowMove.test.ts) |
| 004#S9 | marked: `scenarioColumnDropZone` (test/integration/tableMoves.ts) |
| 005#S1 | written: `typing in one table cell autosaves the whole table with only that cell changed` (test/page/runtimeTableCellSession.test.ts) |
| 005#S3 | written: `a click on the neighbouring cell moves the editor there within the same edit` (test/page/runtimeTableCellSession.test.ts) |
| 005#S4 | written: `a click on a rendered cell that the table model lacks leaves the editor where it was` (test/page/runtimeTableCellSession.test.ts) |
| 005#S5 | marked: `switching table cells posts the pending change immediately` (test/page/runtimeTableCellEditor.test.ts) |
| 005#S7 | written: `only the cell that holds the editor is marked and hides its content` (test/page/runtimeTableCellSession.test.ts) |
| 005#S8 | written: `only the cell that holds the editor is marked and hides its content` (test/page/runtimeTableCellSession.test.ts) |
| 006#S2 | written: `Enter chords and the Done button commit a typed table cell like Enter` (test/page/runtimeTableCellSession.test.ts) |
| 006#S6 | marked: `T35: a popover opened from the cell bar keeps the editor open, outside focus still commits` (test/page/runtimePaletteActions.test.ts) |
| 006#S8 | completed (and renamed): `a click outside any editable block or on a link saves the open cell once` (test/page/fmtableReqTable.requirements.test.ts) |
| 007#S11 | completed: `Escape in a changed table cell cancels and never saves a final table` (test/page/runtimeTableCellEditor.test.ts) |
| 007#S15 | completed: `Escape during IME composition neither cancels nor saves a table cell` (test/page/runtimeTableCellEditor.test.ts) |
| 007#S16 | completed: `Escape during IME composition neither cancels nor saves a table cell` (test/page/runtimeTableCellEditor.test.ts) |
| 007#S17 | written: `after Enter in the added row, a later Escape in that row no longer removes it` (test/page/runtimeTableCellTabRow.test.ts) |
| 008#S4 | completed: `a host refusal of a cell save shows in the table bar; a refused open replaces the loading status` (test/page/fmtableReqTable.requirements.test.ts) |
| 009#S2 | written: `the table bar sits before an anonymous wrapper, else in the body, and leaves with the editor` (test/page/runtimeTableCellSession.test.ts) |
| 009#S3 | written: `the table bar holds seven labelled table operations, then the cell formatting group` (test/page/runtimeTableCellSession.test.ts) |
| 009#S7 | marked: `check_cell_bar_formatting` (test/visual/capture_edit_checks.py) |
| 010#S4 | completed: `table tools cannot delete the header, final body row, or final column` (test/page/modules/markdownTable.test.ts)<br>marked: `table header cannot be deleted from the cell toolbar` (test/page/runtimeTableCellEditor.test.ts)<br>completed: `table toolbar cannot delete the last body row` (test/page/runtimeTableCellEditor.test.ts) |
| 010#S5 | marked: `table cell editing exposes row and column operations and saves the edited table` (test/page/runtimeTableCellEditor.test.ts) |
| 010#S6 | completed: `a row added with the Row below button is not removed by Escape` (test/page/runtimeTableCellTabRow.test.ts) |
| 010#S12 | completed: `a column operation keeps the padding, indentation and outer pipes of every line` (test/page/modules/markdownTable.test.ts) |
| 011#S6 | marked: `P8: a toolbar box is not revealed when only its empty part is under the preview controls` (test/page/runtimeTableCellEditor.test.ts)<br>marked: `a toolbar that is already visible causes no extra scroll` (test/page/runtimeTableCellEditor.test.ts)<br>marked: `the toolbar is not revealed when that would push the selected cell out of the viewport` (test/page/runtimeTableCellEditor.test.ts) |
| 011#S8 | completed: `a later layout change that pushes the toolbar above the reading offset is revealed again` (test/page/runtimeTableCellEditor.test.ts) |
| 012#S7 | completed: `T35: the cell group leaves with the editor` (test/page/runtimePaletteActions.test.ts) |
| 013#S1 | marked: `one-cell edit changes exactly one line: ${entry.name}` (test/page/modules/markdownTablePreservation.test.ts) |
| 013#S4 | completed: `T35: cellSafeEdit leaves escaped pipes and pipe-free text alone, and counts backslashes` (test/page/modules/textEditing.test.ts)<br>completed (and renamed): `T35: already escaped pipes stay single and a colour span escapes its pipes` (test/page/runtimePaletteActions.test.ts) |
| 014#S3 | completed: `filling an empty cell keeps the table's padding` (test/page/modules/markdownTable.test.ts) |
| 014#S5 | completed: `inserting a row after the first body row of a padded table adds one padded line` (test/page/modules/markdownTable.test.ts) |
| 014#S6 | marked: `deleting the first body row of a compact table removes exactly one line` (test/page/modules/markdownTable.test.ts) |
| 014#S7 | completed: `table tools cannot delete the header, final body row, or final column` (test/page/modules/markdownTable.test.ts) |
| 014#S15 | completed: `a body row with text after its closing pipe is a row of the header's columns with a tail` (test/page/modules/markdownTable.test.ts) |
| 015#S1 | completed: `table 3x4 has a header row, a separator and two empty rows` (test/page/modules/editActions.test.ts) |
| 015#S2 | marked: `table 1x1 is a header and its separator` (test/page/modules/editActions.test.ts)<br>completed: `table 9x9 has 9 columns and 9 rows plus the separator` (test/page/modules/editActions.test.ts) |
| 015#S3 | marked: `a table in the middle of a paragraph splits it onto its own lines` (test/page/modules/editActions.test.ts) |
| 015#S5 | marked: `a table after a line break or a blank line adds only the missing blank lines` (test/page/modules/editActions.test.ts)<br>marked: `a table keeps a selection and goes after it` (test/page/modules/editActions.test.ts) |
| 016#S1 | completed: `T26: columnAlign rewrites only the delimiter cell of the caret's column` (test/page/modules/editActions.test.ts)<br>marked: `T26: Column alignment lists left, center and right; a choice rewrites the delimiter cell` (test/page/modules/editPalette.test.ts) |
| 016#S4 | completed: `T26: columnAlign works from a body row, outside pipes and in tables without edge pipes` (test/page/modules/editActions.test.ts) |
| 016#S6 | marked: `aligning a column gives no edit with the caret in a tail, and works in a cell` (test/page/modules/tableRowTailActions.test.ts) |
| 016#S8 | marked: `T26: the GFM mode lists the five proposals, strict mode none of them` (test/page/modules/editPalette.test.ts) |
| 017#S3 | marked: `T30: tableCaption wraps the pipe table at the caret, or inserts a new one` (test/page/modules/editActions.test.ts) |
| 017#S4 | marked: `HTML table and Table with caption in a list-table or HTML table insert after it` (test/page/modules/tableInsertAfterTable.test.ts) |
| 018#S1 | marked: `T25: htmlTable finds the table from its header, delimiter or last row, and from a table after text` (test/page/modules/editActions.test.ts) |
| 018#S3 | completed: `T25: toHtmlTable keeps a model's unicode and empty cells` (test/page/modules/markdownTable.test.ts) |
| 018#S4 | marked: `T25: toHtmlTable omits tbody without rows and alignment attributes without colons` (test/page/modules/markdownTable.test.ts) |
| 018#S5 | completed: `T25: htmlTable outside a pipe table inserts a new 2 x 2 table set apart by blank lines` (test/page/modules/editActions.test.ts) |
| 018#S8 | completed: `T25: htmlTable without table tools still inserts a new table and never throws` (test/page/modules/editActions.test.ts) |
| 020#S5 | marked: `scenarioTableGridPaste` (test/integration/realInput/tableGridPaste.ts) |
| 022#S2 | marked: `CR038: pipeTable converts the list-table under the caret from any line of it` (test/page/modules/editActions.test.ts) |
| 022#S3 | marked: `CR038: a simple HTML table converts to either form` (test/page/modules/editActions.test.ts) |
| 022#S5 | marked: `CR038: no edit and no table: the buttons are not available outside a table` (test/page/modules/editActions.test.ts) |
| 022#S6 | marked: `CR038: the table toolbar converts the pipe table to a list-table in one final save` (test/page/runtimeTableCellEditor.test.ts) |
| 022#S7 | marked: `CR038: the conversion button is off for a table inside a captioned figure` (test/page/runtimeTableCellEditor.test.ts) |
| 022#S11 | marked: `a quoted table's bar disables Convert to list-table and says why` (test/page/runtimeTableInContainer.test.ts) |
| 022#S16 | completed: `a table already in the target form is refused, text that is no table is not recognised` (test/page/modules/listTable.test.ts) |
| 022#S20 | marked: `an escaped pipe is a plain pipe in the list item and escaped again in the pipe table` (test/page/modules/listTable.test.ts)<br>marked: `a list-table cell with a pipe is escaped in the pipe table` (test/page/modules/listTable.test.ts) |
| 022#S21 | completed: `column alignment colons are dropped going to a list-table` (test/page/modules/listTable.test.ts) |
| 022#S22 | completed: `a list-table with several fence styles and options is read` (test/page/modules/listTable.test.ts)<br>marked: `a list-table without header rows gets an empty header in the pipe table` (test/page/modules/listTable.test.ts) |
| 022#S24 | marked: `a table in another style comes back from the round trip as the canonical table` (test/page/modules/listTable.test.ts) |
| 023#S5 | completed: `table cell arrows behave natively with a selection, modifiers, IME or a caret inside a multi-line cell` (test/page/runtimeTableCellEditor.test.ts)<br>completed (and renamed): `a table cell arrow moves to a rendered cell only when the model has it` (test/page/runtimeTableCellEditor.test.ts)<br>marked: `Home and End move the caret inside the table cell input instead of scrolling the table` (test/page/runtimeTableCellEditor.test.ts)<br>written: `ArrowUp and ArrowDown move between the wrapped lines of a long cell before they leave it` (test/walks/tableCellLayout.test.ts) |
| 024#S3 | written: `Tab in the last cell whose save cannot be posted forgets where to reopen the editor` (test/page/runtimeTableCellTabRow.test.ts) |
| 024#S4 | completed: `scenarioTableInContainer` (test/integration/realInput/tableInContainer.ts)<br>marked: `Tab in the last cell of a quoted table adds a prefixed row and the editor reopens in that table` (test/page/runtimeTableInContainer.test.ts)<br>written: `Tab in the last cell of a table inside a GFM alert or a MyST admonition adds a row in the container` (test/page/runtimeTableInContainer.test.ts) |
| 027#S6 | written: `a kept table gets new handles when its header cells change, loses them when it can no longer move` (test/page/runtimeTableHandlesKept.test.ts) |

</details>

<details>
<summary>Test markers corrected</summary>

| Test file | Correction |
| --- | --- |
| page/modules/listTable.test.ts | canonical round trip 022 S23 to S24, S23 added to the lossless test; odd-backslash test loses 014 S9 (keeps 029 S2); list-table-lossy test loses 022 S13; HTML refusal test gains 022 S13; the already-in-the-target-form test gains 022 S17 |
| page/modules/editActions.test.ts | T25 htmlTable tests lose 018 S6, 022 S17, 022 S18; round trip loses 022 S4 (moved to the availability test); columnAlign rewrite 016 S3 to S1; "table 1x1" loses 015 S4 and S7 |
| page/modules/markdownTable.test.ts | toHtmlTable loses 018 S6; short-delimiter tests lose 001 S1 and S4; row with a tail 001 S1 and S5 to S8, and gains 014 S9 |
| page/modules/editPalette.test.ts | columnAlign 016 S3 to S1; duplicate 022 S1 and S19 removed |
| page/modules/tableRowTailActions.test.ts | 016 S2 and S3 to S6 |
| page/modules/tableInsertAfterTable.test.ts | 017 S1 and S2 to S4 |
| page/modules/slashMenu.test.ts | P11 cell palette gains 015 S7 |
| page/modules/fmtableReqTable.requirements.test.ts | "several header rows refused" loses 022 S19 |
| page/fmtableReqTable.requirements.test.ts | two-dash delimiter loses 001 S9, moved to the raw-editor test; "List table button converts after a line break" loses 022 S9 |
| page/runtimeSaveEnds.test.ts | duplicated 007 S12 and S13 lines removed |
| page/runtimeTableCellEditor.test.ts | Row above 010 S1 and S2 to S9; header row loses S9; Row below on the header loses S10; Row minus loses S9; Col left loses S3; Col minus S2 and S11 to S3; arrow loop loses 023 S6; Tab on the last cell gains 024 S1 |
| page/runtimeBlockEditor.test.ts | wrapped cell loses 023 S6 |
| page/runtimeTableCellPaste.test.ts | native paste loses 013 S5 |
| page/runtimeTableCellTabRow.test.ts | hint test loses 024 S1 (keeps 030 S1) |
| page/runtimeTableRowTail.test.ts | tailed row loses 001 S9 |
| core/preview/previewStyles.test.ts | cell surface 001 S8 and S9 to 001 S4 and 003 S2 |
| integration/tableMoves.ts | conversion round trip loses 001 S4 and S5; raw list-table loses 001 S5 |
| integration/realInput/tableRowTokens.ts, tableShortDelimiter.ts | 001 S9 removed |
| visual/capture_cell_editor_checks.py | check_cell_end_key loses 023 S6 |
| visual/tableTabHintScenarios.ts | v30 and v31 lose 024 S1 |

</details>

<details>
<summary>What was added to each completed real-window test (earlier assertions and captures kept)</summary>

| Test | Added |
| --- | --- |
| `scenarioTableCellEnter` | a second round: the editor's name and raw text, the save seen before Enter, then Done, then leaving the cell |
| `scenarioTableInContainer` | typing and Enter in a GitHub alert cell |
| `scenarioRowMoves` | one handle per body row and none for the header, header rows compared, document changes counted, one undo |
| `scenarioTableTab` | Shift+Tab and ArrowRight |
| `scenarioTableStructure` | the table bar's name, place and position text; deleting a row that holds text |
| `scenarioConversionRoundTrip` | text typed just before the press on List table, document changes counted |
| `scenarioTableCellBold` | a second round with a click on the Bold button |

</details>

<details>
<summary>Later changes to tests and markers</summary>

The cell layout walks do not depend on the fonts of the machine. The requirement case "resizing with no editor open touches no text box" now has a test. The test of the kept cell formatting group now reads the table bar on the page. The test "closing the cell editor with Escape or Done leaves no cell with the room property" gains ", and a resize touches nothing".

| Test | Marker change (table cell editor requirement, scenario) |
| --- | --- |
| window resize under the open editor | S5 removed |
| closing with Escape or Done | S1 removed, S5 now asserted |
| 200 px column, Tab to the next cell, 280 px visual scenario | S1 and S6 (S5 for the visual one) moved to S8 |
| field re-fitted on resize | S6 moved to the Done and Cancel test |

</details>

<details>
<summary>No walk takes a shortcut</summary>

`grep -rnE "postMessage|dispatchMessage|__test|testHook|acquireVsCodeApi|\.controller|Controller\b|session\.|Session\b|executeCommand|__okf|window\.__"` over the walk and acceptance files found no match.

</details>

🤖 Generated with [Claude Code](https://claude.com/claude-code)
