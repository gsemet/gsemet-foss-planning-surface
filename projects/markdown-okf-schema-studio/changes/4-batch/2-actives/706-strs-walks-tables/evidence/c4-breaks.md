# C4: each bench walk fails when its path is broken

Each break was made in `src/`, the bench walks of `test/walks/tables.test.ts` were compiled, bundled
and run on Windows, and the file was restored (`work/scratch/c4.py`). `git status --short src` is
empty at the end. None of the breaks is committed.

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

The TABLE-006 S1 break first passed: the padded edit of the walk (" X") left one trailing space, so a
loss of padding could not be seen. The walk now types "!" and expects two trailing spaces.
