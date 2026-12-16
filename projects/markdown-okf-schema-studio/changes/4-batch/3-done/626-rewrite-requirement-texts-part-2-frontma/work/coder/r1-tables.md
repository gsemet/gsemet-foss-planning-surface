# CR-626 round 1, scope tables (coder)

## Checklist

- Titles, statements, headings of the 8 StRS and 27 SwRS: done
- user_need and Preserved stakeholder intent identical, third person: done
- Table form of each SwRS: done (below)
- Splits 011, 014, 024 into 028, 029, 030: done
- Section order and template comments: done (no template comment in the in-force files; the three new files had one, replaced)
- StRS-TABLE-001 approval fields: done (owner must re-approve)
- SwRS-TABLE-022 length: open: body 15957 chars, below 16384; the Driver orders the change in test/core/render/incrementalCorpus.ts
- Wording script on tables: done (zero warnings)
- just check-markers and okfreq validate --check-links: done (pass; the only validate warnings left are in other scopes)
- Citations of 011#S9, 014#S10-S14, 024#S2: done (none left in the repository)
- StRS Main paths for the three new SwRS: open: not added
- Generated fields (derived_by, implemented_in_files, tested_in_files, Links blocks) of the new SwRS and their StRS: open: left to requirements-update

## Old and new title and statement

### StRS-TABLE-001
- old title: A writer edits a table cell in place and never loses the text
- new title: A writer edits a table cell in place and never loses the text
- old statement: When a writer in edit mode clicks a cell of a pipe table, the Studio SHALL open an editor for the raw Markdown of that cell inside the cell, growing the cell to fit while the table keeps its layout, save the text shortly after typing stops, keep every change when the writer moves to another cell, commit on Enter, Done or leaving the cell, drop the text on Escape or Cancel, and save the typed text before the preview leaves the document.
- new statement: When a writer in edit mode clicks a cell of a pipe table, Markdown OKF Studio SHALL open an editor for the raw Markdown of that cell inside the cell, keep every change, and save the typed text before the preview leaves the document.
- old need: As a writer, I click a table cell in edit mode and edit its Markdown right where it is, without the table moving or the other columns changing width; I move between cells without losing a change; I finish a cell with Enter, with Done or by clicking elsewhere; I press Escape or Cancel and the cell goes back to what it was; I follow a link, press Back or switch tab and my text is in the document; and I am told why when a cell could not be opened or saved.
- new need: A writer needs to edit a table cell right where it is shown, without losing a change, so that the table keeps its layout and the text always reaches the document.

### StRS-TABLE-002
- old title: A table row or column moves by its handle in edit mode
- new title: A writer moves a table row or column by its handle in edit mode
- old statement: While a writer edits a document, the Studio SHALL show a handle beside each body row and above each column of a table, and moving a row or a column by dragging its handle or with the keyboard SHALL reorder the rows or the columns as one undoable edit.
- new statement: While a writer edits a document, Markdown OKF Studio SHALL show a handle beside each body row and above each column of a table, so that dragging a handle or using the keyboard reorders the rows or columns as one undoable edit.
- old need: As a writer, I reorder the rows and the columns of a table by dragging a handle, or with the keyboard, without cutting and pasting lines or cells, and one undo puts them back.
- new need: A writer needs to reorder the rows and columns of a table with a handle or the keyboard so that no cutting and pasting of lines or cells is needed and one undo puts them back.

### StRS-TABLE-003
- old title: Tab, arrows and editing keys work in a table cell
- new title: A writer moves through table cells and edits them with the keyboard
- old statement: When a writer presses Tab, Shift+Tab or an arrow key in a table cell editor, the Studio SHALL move the editor to the next cell in that direction, with Tab in the last cell adding a row, and for Home, End, undo, redo, select all or a wrapping marker act on the text of that cell only.
- new statement: When a writer presses Tab, Shift+Tab or an arrow key in a table cell editor, Markdown OKF Studio SHALL move the editor to the next cell in that direction, adding a row after Tab in the last cell, and let editing keys act on the text of that cell only.
- old need: As a writer, I move through a table with the keyboard, cell by cell, and add a row by pressing Tab in the last cell; I use the keys I know in a cell and they edit the cell, not the page or the source document.
- new need: A writer needs to move through a table and edit its cells with the keyboard so that the keys known from a text box act on the cell, not on the page or the source document.

### StRS-TABLE-004
- old title: A table bar locates the writer and edits rows and columns
- new title: A writer sees and edits table rows and columns from a table bar
- old statement: While a writer edits a table cell, the Studio SHALL show a labelled bar of table actions directly above the table with the position of the selected cell, without covering any row, keep it in view for a tall table, and add or remove the row or column next to the selected cell when a row or column button is pressed, keeping the editor open on the new position.
- new statement: While a writer edits a table cell, Markdown OKF Studio SHALL show a labelled table bar above the table with the position of the selected cell, keep it in view for a tall table, and let its row and column buttons add or remove the neighbouring row or column.
- old need: As a writer, I see the table actions with text labels above the table and I always know which header or row and which column I am in; I add or delete a row or a column with one button and keep typing where I was; and I scroll down a long table while editing with the row and column buttons within reach.
- new need: A writer needs labelled table actions and the position of the selected cell above the table so that rows and columns can be added or deleted without losing the place.

### StRS-TABLE-005
- old title: A writer converts a table between pipe, list-table and HTML forms
- new title: A writer converts a table between pipe, list-table and HTML forms
- old statement: When a writer asks to convert a table between a Markdown pipe table, a MyST list-table and a simple HTML table, the Studio SHALL write it in the other form without losing content, or change nothing and say why.
- new statement: When a writer asks to convert a table between a pipe table, a list-table and a simple HTML table, Markdown OKF Studio SHALL write it in the other form without losing content, or change nothing and say why.
- old need: As a writer, I convert a table between a Markdown pipe table, a MyST list-table and a simple HTML table, and I am told when a conversion is refused instead of silently losing content.
- new need: A writer needs to convert a table between a pipe table, a list-table and a simple HTML table so that a refused conversion is told and never silently loses content.

### StRS-TABLE-006
- old title: A table edit changes only the lines it touches
- new title: A reviewer sees a table edit change only the lines it touches
- old statement: When a writer saves a table edit, the Studio SHALL change only the lines the edit touched and keep the table's padding, alignment, escaping, indentation and line endings.
- new statement: When a writer saves a table edit, Markdown OKF Studio SHALL change only the lines the edit touched, keeping the padding, alignment, escaping, indentation and line endings of the table.
- old need: As a reviewer, I see a one-line diff for a one-cell edit, and the table's layout in the source is the one the author wrote.
- new need: A reviewer needs a one-cell edit to give a one-line diff so that the layout of the table in the source stays the one the author wrote.

### StRS-TABLE-007
- old title: A writer formats the text of a table cell
- new title: A writer formats the text of a table cell
- old statement: When a writer applies bold, italic, a link, a colour or another inline format in a table cell editor, from the Cell formatting group of the table bar, a shortcut or the slash menu of the cell, the Studio SHALL change only the text of that cell, keep the row intact and save the cell with its formatted text.
- new statement: When a writer applies an inline format in a table cell editor, Markdown OKF Studio SHALL change only the text of that cell and save the cell with its formatted text.
- old need: As a writer, I format text in a table cell from the bar, with a shortcut or from the slash menu as simply as in a paragraph, and the table keeps its shape.
- new need: A writer needs to format text in a table cell from the bar, with a shortcut or from the slash menu so that it is as simple as in a paragraph and the table keeps its shape.

### StRS-TABLE-008
- old title: A writer inserts and shapes a table from the palette
- new title: A writer inserts and shapes a table from the palette
- old statement: When a writer chooses Table, HTML table, Column alignment or Table with caption in the palette or the slash menu of a block editor, the Studio SHALL insert the new table after the selection on its own lines, or change the table at the caret, without the writer typing the Markdown by hand.
- new statement: When a writer chooses Table, HTML table, Column alignment or Table with caption in a block editor, Markdown OKF Studio SHALL insert the new table after the selection on its own lines, or change the table at the caret.
- old need: As a writer, I insert a table of the size I want, align a column, give the table a caption or turn it into an HTML table without typing the Markdown by hand.
- new need: A writer needs to insert a table of a chosen size, align a column, give a table a caption or turn it into an HTML table so that no Markdown has to be typed by hand.

### SwRS-TABLE-001 (form: pipe table (a plain list-table opens the cell editor too, see Meaning corrected))
- old title: A click on a pipe table cell opens a cell editor in place
- new title: A click on a pipe table cell opens a cell editor in place
- old statement: When edit mode is on and the writer clicks a cell of a rendered pipe table, the extension SHALL open a region named "Markdown table cell editor" inside that cell, ask the host for the line range of the table block, and fill the cell text box with the raw Markdown of the cell or, when the block is not an editable pipe table, open the whole block in the raw Markdown editor.
- new statement: When edit mode is on and a writer clicks a cell of a pipe table, Markdown OKF Studio SHALL open an editor for the raw Markdown of that cell in place, or open the whole block in the raw Markdown editor when the block is not an editable pipe table.

### SwRS-TABLE-002 (form: pipe table or list-table)
- old title: Table row handle reorders body rows in edit mode
- new title: A row handle reorders the body rows of a pipe table or a list-table
- old statement: When the writer drags the handle of a body row of a pipe table or a list-table in edit mode onto another row, or presses Alt+Up or Alt+Down on that handle, the extension SHALL move that row to the new position as one source edit and keep the header rows in place.
- new statement: When a writer drags the handle of a body row of a pipe table or a list-table in edit mode onto another row, or presses Alt+Up or Alt+Down on it, Markdown OKF Studio SHALL move that row as one source edit and keep the header rows in place.

### SwRS-TABLE-003 (form: pipe table)
- old title: The cell text box wraps and fits its text in the block editor font
- new title: A pipe table cell editor wraps its text in the block editor font
- old statement: When a cell editor is open, the extension SHALL style its text box with the same editor font family, font size and line height as the block editor, wrap the cell text inside the cell with the text box fitted to it, and place a Done button and a Cancel button under the text box inside the cell, compact and wrapping within the column, and in edit mode keep every table cell at least 8em wide and the cell being edited at least 300 px wide, or as wide as the table's box allows in a narrower pane, never under 8em.
- new statement: When a writer opens a cell editor in a pipe table, Markdown OKF Studio SHALL show its text box in the block editor font, wrapped and fitted to the cell, with Done and Cancel buttons under it inside the cell.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-004 (form: pipe table or list-table)
- old title: Table column handle reorders columns in edit mode
- new title: A column handle reorders the columns of a pipe table or a list-table
- old statement: When the writer drags the handle above a column of a pipe table or a list-table in edit mode onto another column, or presses Alt+Left or Alt+Right on that handle, the extension SHALL move that column to the new position in every row as one source edit.
- new statement: When a writer drags the handle above a column of a pipe table or a list-table in edit mode onto another column, or presses Alt+Left or Alt+Right on it, Markdown OKF Studio SHALL move that column in every row as one source edit.

### SwRS-TABLE-005 (form: pipe table)
- old title: A cell edit saves the whole table and moves between cells without reopening
- new title: A pipe table cell edit saves the whole table in one edit session
- old statement: When the writer types in a cell text box and then moves the editor to another cell of the table, the extension SHALL keep every change made in any cell, so that the autosave carries the whole serialised table and not only the edited cell, and keep the same edit session, so that moving between cells does not reopen the editor and the whole session is one undo step.
- new statement: When a writer types in a cell editor of a pipe table and moves to another cell, Markdown OKF Studio SHALL keep every change of the session, so that the autosave carries the whole table and the session is one undo step.

### SwRS-TABLE-006 (form: pipe table)
- old title: Enter, Done, leaving the cell or a click elsewhere commits the cell
- new title: A pipe table cell edit commits on Enter, Done or leaving the cell
- old statement: When the writer presses Enter in the cell text box, with or without Cmd, Ctrl or Shift, presses Done, leaves the cell editor or clicks elsewhere on the page, the extension SHALL insert no line break and commit the cell by posting the table as a final previewEditSave, and post no save when the table text equals the text the host sent and no autosave reached the document.
- new statement: When a writer presses Enter or Done in a cell editor of a pipe table, or leaves the cell editor or clicks elsewhere, Markdown OKF Studio SHALL insert no line break and commit the cell.

### SwRS-TABLE-007 (form: pipe table)
- old title: Escape cancels the open cell edit only, except during a composition
- new title: Escape closes a pipe table cell editor and drops only that cell text
- old statement: When the writer presses Escape in a cell editor outside an IME composition, the extension SHALL close the editor and drop the text typed in that cell only, keep the text of the cells left earlier in the session with Tab, an arrow key or a click, show in the preview what the buffer holds, remove a row that Tab added in that session when every cell of it is empty, and, during an input-method composition, leave the editor open and post nothing.
- new statement: When a writer presses Escape in a cell editor of a pipe table outside an input-method composition, Markdown OKF Studio SHALL close the editor and drop only the text typed in that cell.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-008 (form: pipe table)
- old title: A host refusal is shown in the cell and keeps the typed text
- new title: A refused pipe table cell edit shows its reason and keeps the text
- old statement: When the host answers an open or a save of a cell editor with an error, the extension SHALL show the host's message in the status line of the editor, which is in the table bar once the text box exists, and on a refused save drop the pending navigation, leave the editor open and keep the typed text.
- new statement: If the host refuses the opening or the save of a cell editor of a pipe table, Markdown OKF Studio SHALL show the host message in the status line of the editor and keep the typed text.

### SwRS-TABLE-009 (form: pipe table or list-table)
- old title: A labelled table bar above the table tells the position and holds the buttons
- new title: A table bar above a pipe table or list-table shows the cell position
- old statement: When a cell editor opens in a table, the extension SHALL create once a toolbar named "Table row and column actions" in the page flow directly above the table, showing seven labelled operation buttons and a status with the position of the selected cell, keep it while the editor moves between cells of that table, and remove it when the editor closes.
- new statement: When a cell editor opens in a pipe table or a list-table, Markdown OKF Studio SHALL show a labelled table bar directly above the table with the position of the selected cell, keep it while the editor moves between cells and remove it when the editor closes.

### SwRS-TABLE-010 (form: pipe table or plain list-table)
- old title: Row and column buttons add and remove rows and columns
- new title: The table bar buttons add and remove rows and columns
- old statement: When the writer presses a row or column button of the table bar, the extension SHALL insert an empty row or column before (Row above, Col left) or after (Row below, Col right) the selected one, or delete the selected body row or column, store the text typed in the current cell, keep the text of every other cell and the style of every line, select the new or nearest remaining row or column, save the table and reopen the editor at the new position once the page rendered it again, with Row above disabled in the header row and Row − and Col − disabled where the table model refuses the deletion, offer the same buttons on a plain list-table (one header row, one-line cells, no title, label or option other than header-rows) and write its changed grid back as a list-table, change only the lines the operation concerns (a column operation keeps the padding, the indentation and the outer pipes of every line), and close the popover, link panel and slash menu of the cell it leaves.
- new statement: When a writer presses a row or column button of the table bar in a pipe table or a plain list-table, Markdown OKF Studio SHALL insert an empty row or column next to the selected one, or delete the selected body row or column, and reopen the editor at the new position.

### SwRS-TABLE-011 (form: pipe table or list-table)
- old title: The table bar rides down with a tall table and stays visible
- new title: The table bar stays visible while a cell editor is open
- old statement: When a cell editor is open and the table bar would lie under the sticky band or the preview controls, the extension SHALL keep the bar visible, by translating it down with a tall table to 4 px below the usable top and never past the end of the table, and by scrolling the page up by exactly the missing distance when the bar appears above the reading offset. The bar SHALL paint above the row and column handles, so that no handle takes a press meant for a button of the bar.
- new statement: While a cell editor is open in a pipe table or a list-table and the table bar would lie under the sticky band or the preview controls, Markdown OKF Studio SHALL keep the table bar visible.

### SwRS-TABLE-012 (form: pipe table or plain list-table)
- old title: The table bar's cell group formats the cell text
- new title: The table bar adds a Cell formatting group while a cell editor is open
- old statement: When a cell editor is open, the extension SHALL add to the table bar, after a separator, a group named "Cell formatting" holding only the palette buttons allowed in a cell and no mode selector, and apply its buttons, their shortcuts and the cell slash menu to the cell text.
- new statement: When a cell editor is open in a pipe table or a plain list-table, Markdown OKF Studio SHALL add a Cell formatting group to the table bar, with only the actions allowed in a cell, and apply its buttons, shortcuts and slash menu to the cell text.

### SwRS-TABLE-013 (form: pipe table)
- old title: Pipes in cell text are escaped and line breaks become spaces
- new title: A pipe table cell escapes pipes and turns line breaks into spaces
- old statement: When the writer types text into a table cell or inserts text into a cell from the table bar, the extension SHALL write the pipes of that text as \| so that the edited row keeps its cell count, and replace every line break of text inserted from the bar or pasted into the cell with a space.
- new statement: When a writer types text into a cell of a pipe table or inserts text into it from the table bar, Markdown OKF Studio SHALL escape each pipe of that text so that the row keeps its cell count, and turn each inserted or pasted line break into a space.

### SwRS-TABLE-014 (form: pipe table)
- old title: Editing one cell changes exactly one line of the source
- new title: Editing one pipe table cell changes exactly one line of the source
- old statement: When a table is parsed and written back after a cell edit, a row insertion, a row deletion or no change, the extension SHALL change only the line the edit concerns, so that a cell edit changes one line, a new row adds one line, a deleted row removes one line and an unchanged table gives back exactly the original text; when a row is split into cells it SHALL accept rows with or without leading and trailing pipes, keep a pipe escaped with a backslash within its cell, and split a cell at every other pipe, also one inside a code span, as the preview does.
- new statement: When a writer edits a pipe table by a cell edit, a row insertion or a row deletion, Markdown OKF Studio SHALL change only the line the edit concerns, and give back exactly the original text when nothing changed.

### SwRS-TABLE-015 (form: pipe table)
- old title: The Table action inserts a pipe table of the chosen size on its own lines
- new title: The Table action inserts a pipe table of the chosen size
- old statement: When the writer runs the Table action with a size of R x C, 1 to 9 each, in a block editor, the extension SHALL insert after the end of the selection a pipe table of C columns with a header row of cells "Column 1" to "Column C", a --- delimiter row and R minus 1 empty body rows, add only the blank lines needed to set it apart, leave the selection untouched and select the first header cell, and insert nothing for a missing, malformed or out-of-range size.
- new statement: When a writer runs the Table action with a size of rows by columns in a block editor, Markdown OKF Studio SHALL insert a pipe table of that size after the selection, with a header row, a delimiter row and empty body rows, and select its first header cell.

### SwRS-TABLE-016 (form: pipe table)
- old title: Column alignment sets the colons of the caret's column
- new title: Column alignment sets the colons of a pipe table column
- old statement: When the writer runs Column alignment with left, center or right, the extension SHALL rewrite only the cell of the delimiter row that belongs to the caret's column, with a colon on the left (left), on both sides (center) or on the right (right) of its dashes, keeping at least three dashes.
- new statement: When a writer runs Column alignment with left, center or right in a pipe table, Markdown OKF Studio SHALL rewrite only the delimiter cell of the caret column with a colon on the matching side, keeping at least three dashes.

### SwRS-TABLE-017 (form: pipe table)
- old title: Table with caption wraps the table at the caret in a table directive
- new title: Table with caption wraps a pipe table in a table directive
- old statement: When the writer runs Table with caption, the extension SHALL wrap the pipe table at the caret in a :::{table} Caption directive, or insert a new captioned 2 x 2 table when the caret is outside a pipe table, and select the word Caption.
- new statement: When a writer runs Table with caption, Markdown OKF Studio SHALL wrap the pipe table at the caret in a table directive with a caption, or insert a new captioned pipe table when the caret is outside a pipe table, and select the word Caption.

### SwRS-TABLE-018 (form: pipe table)
- old title: HTML table converts or inserts an HTML table
- new title: HTML table converts a pipe table or inserts an HTML table
- old statement: When the writer runs HTML table, the extension SHALL replace the pipe table at the caret with an HTML table whose first row is in thead and whose other rows are in tbody, and, with the caret outside a pipe table, insert a new HTML table of two columns and one empty body row after the selection, set apart by blank lines, with Column 1 selected.
- new statement: When a writer runs HTML table, Markdown OKF Studio SHALL replace the pipe table at the caret with an HTML table, or insert a new HTML table after the selection when the caret is outside a pipe table.

### SwRS-TABLE-019 (form: any table form)
- old title: An outside change of the table under an open cell editor closes the editor and shows the buffer
- new title: A change outside the preview closes the cell editor of its table
- old statement: When the document changes outside the preview (an undo, a redo, a revert of the file or a write by another tool) over the source lines of the table whose cell editor the page has open, the extension SHALL let the render of the new buffer reach the page at once, release the host's edit of that table without writing, and have the page close the cell editor without saving it, so the table shows what the buffer holds.
- new statement: When the document changes outside the preview over the source lines of a table, in any table form, whose cell editor is open, Markdown OKF Studio SHALL close that cell editor without saving it, so that the table shows what the buffer holds.

### SwRS-TABLE-020 (form: pipe table or list-table)
- old title: A spreadsheet paste into a table cell fills the cells from that cell
- new title: A spreadsheet paste into a table cell fills the cells from that cell
- old statement: When the writer pastes into a cell text box a text that holds a tab, the extension SHALL write its values into the cells from the open cell rightwards and downwards, add the missing columns at the right and the missing rows at the end, save the table in one edit and reopen the editor in that cell.
- new statement: When a writer pastes text that holds a tab into a cell editor of a pipe table or a list-table, Markdown OKF Studio SHALL write its values into the cells from the open cell rightwards and downwards, add the missing columns and rows, and save the table in one edit.

### SwRS-TABLE-021 (form: pipe table)
- old title: A pipe table inside a quote or an admonition is edited cell by cell, its container prefix kept
- new title: A pipe table in a quote or an admonition is edited cell by cell
- old statement: When the writer clicks a cell of a pipe table inside a blockquote, a GFM alert or a MyST admonition in edit mode, the extension SHALL open the cell editor and the table bar, write every table line back with its container prefix, leave the other lines of the container unchanged, and fall back to the raw block editor when the table cannot be located safely.
- new statement: When a writer clicks a cell of a pipe table inside a blockquote, a GFM alert or a MyST admonition in edit mode, Markdown OKF Studio SHALL open the cell editor and write every table line back with its container prefix, or open the raw block editor when the table cannot be located safely.

### SwRS-TABLE-022 (form: pipe table, list-table, HTML table)
- old title: A table converts between pipe, list-table and HTML forms without loss, or is refused with a reason
- new title: A table converts between pipe table, list-table and HTML forms
- old statement: When the writer converts a table between a pipe table, a {list-table} and a simple HTML table, from the table bar, the palette or the slash menu, the extension SHALL replace it in one edit with the other form, keeping its cells, escaped pipes and header row and carrying the alignment only where the target form has it, or SHALL change nothing and give a reason ending Nothing was changed when the conversion would lose content.
- new statement: When a writer converts a pipe table, a list-table or a simple HTML table to another of these forms, Markdown OKF Studio SHALL replace it in one edit with the other form, keeping its cells and header row, or change nothing and give a reason when the conversion would lose content.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-023 (form: pipe table)
- old title: Tab and the arrow keys move between table cells
- new title: Tab and the arrow keys move the cell editor between table cells
- old statement: When the writer presses Tab, Shift+Tab or an arrow key at the edge of the text in a cell text box, the extension SHALL move the editor to the next, previous or neighbouring rendered cell with the caret at the end of its text (at the start for the cell to the right and the cell below), and SHALL leave the key to the browser or hand it to block-to-block navigation when no cell can take it.
- new statement: When a writer presses Tab, Shift+Tab or an arrow key at the edge of the text in a cell editor of a pipe table, Markdown OKF Studio SHALL move the editor to the next, previous or neighbouring cell, or leave the key to the browser or to block navigation when no cell can take it.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-024 (form: pipe table)
- old title: Tab in the last cell adds a row and shows the hint
- new title: Tab in the last cell of a pipe table adds a row
- old statement: When the writer presses Tab in the last cell of the last row of a table, the extension SHALL post a final save with an extra empty row and open the editor in its first cell, and the cell editor of that last cell SHALL show the hint Tab: new row before Done and Cancel.
- new statement: When a writer presses Tab in the last cell of the last row of a pipe table, Markdown OKF Studio SHALL save the table with an extra empty row at the end and open the editor in the first cell of the new row.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-025 (form: pipe table)
- old title: The cell left shows its typed text rendered
- new title: A cell the editor leaves shows the text just typed
- old statement: When the writer moves the editor away from a cell whose text was typed or changed, the extension SHALL show in that cell the text just typed, rendered as inline Markdown, without waiting for a render.
- new statement: When a writer leaves a cell of a pipe table whose text was changed, by Tab, Shift+Tab or an arrow key, Markdown OKF Studio SHALL show in that cell the text just typed, rendered as inline Markdown, without waiting for a re-render.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-026 (form: any table form)
- old title: The cell editor is revealed in the table's scroll box
- new title: The cell editor is revealed in the scroll box of a wide table
- old statement: When the editor moves to a cell of a table wider than the pane, the extension SHALL scroll the table's sideways scroll box by the smallest amount that brings the cell and its editor inside it, without scrolling the page.
- new statement: When the cell editor opens or moves in a table, in any table form, that scrolls sideways in its own box, Markdown OKF Studio SHALL bring that cell and its editor into the visible part of the box without scrolling the page.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-027 (form: pipe table or list-table)
- old title: A content patch keeps the move handles of the tables it kept
- new title: A content patch keeps the move handles of the tables it kept
- old statement: While edit mode is on, when a content patch keeps a table in place with the same rows and header cells, the page SHALL keep that table's row and column handles as the same elements and write only what changed.
- new statement: While edit mode is on and a content patch keeps a pipe table or a list-table in place with the same rows and header cells, Markdown OKF Studio SHALL keep the row and column handles of that table as the same elements and write only what changed.
- the old body text differed from the old description: its extra clauses were already in the scenarios (S lists) or are details of the old text now only in scenarios and verification notes; 007 session mark -> new S17; 027 definition of a kept table -> new S6

### SwRS-TABLE-028 (form: pipe table or list-table)
- new requirement (split)
- title: The table bar paints above the row and column handles
- statement: While a cell editor is open in a pipe table or a list-table, Markdown OKF Studio SHALL paint the table bar above the row and column handles, so that no handle takes a press meant for a button of the bar.

### SwRS-TABLE-029 (form: pipe table)
- new requirement (split)
- title: A pipe table row splits into cells at every unescaped pipe
- statement: When a row of a pipe table is read into cells, Markdown OKF Studio SHALL accept rows with or without outer pipes, keep a pipe escaped with a backslash in its cell and split the cell at every other pipe, as the preview does.

### SwRS-TABLE-030 (form: pipe table)
- new requirement (split)
- title: The last cell of a pipe table shows the Tab new row hint
- statement: While the cell editor is in the last cell of the last row of a pipe table, Markdown OKF Studio SHALL show the hint Tab: new row in its actions row, before the Done and Cancel buttons.

## Splits and single behaviours

- SwRS-TABLE-011: split. Bar visibility (S1-S8) stays; old S9 moved to SwRS-TABLE-028 as S1; relates_to both ways. Markers 011#S9 -> 028#S1 in test/core/preview/previewStyles.test.ts, test/build/test_table_bar_flow.py (2 lines), test/visual/capture_table_menu.py; new @implements_req TABLE-028 at TABLE_MENU_CSS in src/core/preview/styles/tableEditStyles.ts.
- SwRS-TABLE-014: split. Write-back (S1-S9, S15) stays; old S10-S14 (cell splitting) moved to SwRS-TABLE-029 as S1-S5. Markers 014#S10, S11, S12, S13, S14 -> 029#S1, S2, S3, S4, S5 in test/page/modules/markdownTable.test.ts and listTable.test.ts; @implements_req of splitRow in src/page/modules/markdownTable.ts moved from 014 to 029.
- SwRS-TABLE-024: split. Tab adds a row (S1, S3, S4) stays; old S2 (hint) moved to SwRS-TABLE-030 as S1. Markers 024#S2 -> 030#S1 in test/integration/realInput/tableTabRow.ts, test/page/runtimeTableCellTabRow.test.ts (2), test/visual/capture_table_tab_hint.py, test/visual/tableTabHintScenarios.ts (2); @implements_req 030 added at isTabNewRowCell and moved at createTabHint (src/page/modules/tableTabRow.ts) and at the hint in src/page/features/tableCellEditor.ts.
- One behaviour (read, not split): 001, 002, 003, 004, 005, 006, 007 (Escape; row removal and IME composition are scenarios), 008, 009, 010 (insert and delete buttons; refusals are scenarios), 012, 013, 015, 016, 017, 018, 019, 020, 021, 022 (conversion; refusals are scenarios), 023, 025, 026, 027.
- scripts/marker-baseline.json: unchanged.

## Marker lines per requirement (HEAD / now)

- TABLE-001: 33 / 33
- TABLE-002: 68 / 68
- TABLE-003: 26 / 26
- TABLE-004: 60 / 60
- TABLE-005: 3 / 3
- TABLE-006: 11 / 11
- TABLE-007: 43 / 43
- TABLE-008: 4 / 4
- TABLE-009: 12 / 12
- TABLE-010: 32 / 32
- TABLE-011: 22 / 18
- TABLE-012: 11 / 11
- TABLE-013: 7 / 7
- TABLE-014: 14 / 8
- TABLE-015: 8 / 8
- TABLE-016: 9 / 9
- TABLE-017: 4 / 4
- TABLE-018: 9 / 9
- TABLE-019: 19 / 19
- TABLE-020: 20 / 20
- TABLE-021: 43 / 43
- TABLE-022: 35 / 35
- TABLE-023: 12 / 12
- TABLE-024: 14 / 6
- TABLE-025: 10 / 10
- TABLE-026: 8 / 8
- TABLE-027: 10 / 10
- TABLE-028: 0 / 5
- TABLE-029: 0 / 6
- TABLE-030: 0 / 9

## Other points

- Uncovered scenarios: 007#S17 (Tab-row mark lives for one session) has no test marker; 027#S6 (what makes a table kept) is exercised by test/page/runtimeTableHandlesKept.test.ts but carries no marker.
- Meaning corrected: none in the statements. Reported: a plain list-table also opens the cell editor (src/page/features/blockSourceEditor.ts; test "a plain {list-table} opens the cell editor" in test/page/runtimeTableCellEditor.test.ts) while SwRS-TABLE-001 says pipe table and its scenario S8 title says only a well-formed pipe table.
- Known issues: none added.
- Requirements in the wrong scope: none moved; SwRS-TABLE-019 (host render timing) and 027 (handles kept by a content patch) are close to the editing and preview scopes and stay in tables.
- Approved StRS changed: StRS-TABLE-001. Title unchanged (A writer edits a table cell in place and never loses the text). Old and new statement and need are in the table above. The statement lost its list of clauses (growing cell, autosave, commit, drop, move to another cell); they now sit in Rationale and constraints. approved_at set to 2026-12-16T14:25:52+01:00, approved_by unchanged (gaetan@xeberon.net).
- SwRS-TABLE-022 body length: base (HEAD) 16495 chars, now 15957 chars (limit 16384). test/core/security/incrementalSanitizeCorpus.test.ts: 30 pass, 1 fail (this file). No padding was added.
- Guidelines vs spec: no difference met. The three files made by okfreq new had CRLF; they were saved with LF as .gitattributes requires.
- StRS-TABLE-002, 003, 004 and 006 got a new title that names the actor.
- SwRS-TABLE-001 scenario S8 was not renamed (see Meaning corrected).
