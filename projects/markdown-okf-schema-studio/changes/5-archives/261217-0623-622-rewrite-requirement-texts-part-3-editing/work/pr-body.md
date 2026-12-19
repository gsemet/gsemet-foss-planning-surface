> **Do not merge yet.** The owner's review of the approved StRS this pull request changes (StRS-EDIT-003, 006, 009 and 015, listed under "Approved requirements changed") is pending. Merge only after that review.

## Summary

Rewrites the requirement texts of the `editing` scope (19 StRS, 133 SwRS, and four new SwRS) under the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, the cases of a behaviour as typed scenarios, and the implementation details (message names, setting keys, pixels, milliseconds) in the verification notes. Nothing the extension does changes: only requirement texts, and the marker, comment and test-title lines that follow four splits.

## Deliverables

- Wording check on the scope: 141 warnings at the base, 0 at the head (`description-length` 70, `title-length` 43, `one-shall` 20, `implementation-detail` 8, all gone). Whole bundle: 410 warnings at the base, 269 at the head; no other scope's count grows.
- Four SwRS that carried two behaviours are split, the original keeping its id:
  - SwRS-EDIT-005 (opening the editor) and new SwRS-EDIT-134 (the hit area of a horizontal rule);
  - SwRS-EDIT-031 (the host lock of an open block edit) and new SwRS-EDIT-135 (an outside change ends the edit);
  - SwRS-EDIT-045 (moving a list item) and new SwRS-EDIT-136 (the move handle beside each item);
  - SwRS-EDIT-105 (the Edit figure button) and new SwRS-EDIT-137 (the figure form).
  Each pair `relates_to` each other; markers, Main paths and Related requirements follow the moved scenarios. `scripts/marker-baseline.json` does not grow.
- The owner decision of SwRS-EDIT-011 (a window blur commits and closes the open editor, by design) moves from its Rationale section to the Rationale and constraints of StRS-EDIT-004. SwRS no longer carry a Rationale section.
- Every SwRS has its Verification notes filled from the tests it cites and placed before Known issues and Related requirements; every scenario has a kind.
- One dated entry in `requirements/tiers/log.md`.

### Approved requirements changed (owner review requested before the merge)

Form only, same meaning: StRS-EDIT-003, 006, 009 and 015. `approved_by` and `approved_at` are set at this change. Titles of 003, 006 and 015 are unchanged; StRS-EDIT-006 went from two SHALL to one; StRS-EDIT-009 is retitled "A writer's preview edits land exactly or are refused with a reason". The old and new title, description and user need of each are in Details. The owner's review has to be requested on this pull request before the merge.

### Lists

- **Uncovered scenarios** (no `@tests_req` marker; no test written, by design): SwRS-EDIT-051 S7 and SwRS-EDIT-052 S5 (new scenarios whose tests exist without a marker); the other scenarios without a marker predate this change. All scenarios of the four new SwRS carry a marker.
- **Meaning corrected** (text found wrong against the code): StRS-EDIT-002 (a read-only file keeps its Edit button and the write is refused with a reason), StRS-EDIT-011 (four sets, not three), StRS-EDIT-012 ("in reach", not "visible"), StRS-EDIT-016 (URL paste and file drop added to the user need), reference fixes to retired ids in SwRS-EDIT-004, 038, 039, scenario headings of SwRS-EDIT-071, SwRS-EDIT-132 (description and body agree). No approved StRS had a meaning correction.
- **Known issues**: none added; kept SwRS-EDIT-004, 018, 022, 032 and, as a Known issues section, two limits of SwRS-EDIT-056.
- **Requirements in the wrong scope** (left in place): SwRS-EDIT-019 S5, 041 and the raw-copy group SwRS-EDIT-054..069 with StRS-EDIT-010 (`preview`); SwRS-EDIT-107..110 (`workspace`); SwRS-EDIT-114 (`trust`); SwRS-EDIT-132 (`preview`); SwRS-EDIT-128 (weakly `delivery`). StRS-EDIT-011 keeps "a maintainer" as a second actor, which the glossary reserves to `delivery`.
- **Every SwRS read for a split**: split: 005, 031, 045, 105. One behaviour, clauses made scenarios: all the others, including the candidates 004, 015, 019, 024, 027, 068, 070, 072, 077, 079, 088, 096, 104, 116, 129, 130.

## Changes

- `requirements/tiers/strs/editing/`, `requirements/tiers/swrs/editing/`: all texts; new SwRS-EDIT-134..137.
- Generated fields, Links blocks and indexes of the bundle (`just requirements-update`); Main paths, `depends_on`, `relates_to` and Related requirements of other scopes that cite a split id.
- Marker, comment and test-title lines in `src/` and `test/` (marker, comment and test-title lines only, for this change's own commit).
- `requirements/tiers/log.md`: the dated entry.
- The wording script and its test are untouched: no `editing` requirement was pinned by the test.

## Impacts

No visual change: the requirement texts are read in the repository and in the requirements viewer; the extension behaves as before.

## Blast radius

Grade: 1. Requirement texts only; the source and test files change by marker, comment or test-title lines. A plain `git revert` restores the previous texts.

## Autonomous decisions

- Splits decided by the rule "two observable behaviours make two SwRS; refusals, boundaries and failures stay scenarios": four splits, the rest one behaviour.
- A few stale `@tests_req` fragments of the originals (EDIT-005#S10, EDIT-045#S3) pointed at a scenario the test does not check; each test was read and the fragment retargeted to the scenario it checks (ten lines: EDIT-005 to S1 once, S3 four times and S4 once; EDIT-045 to S4 four times).
- The `title-imperative` warnings on other scopes are untouched.

## Known gaps

- The wrong-scope requirements above stay in `editing`; moving them is a later decision.
- The scenarios listed as uncovered have no marker; no test is added here.
- The owner's review of the four approved requirements is not yet requested on the forge (the owner opened this pull request); request it before the merge.

## Test plan

- [x] New or changed tests: none, no behaviour change (the wording test and the markers still pass)
- [x] Requirements: SwRS reworded, four SwRS added with their markers, `just requirements-update` run
- [x] Changelog: No user-facing change
- [x] Local gates at `250380d`: `just requirements-lint` (validate, lint, log, coverage, main paths, wording, use case diagrams), `just requirements-ids-check` and `just check-markers`: pass
- [x] Review: approved at `250380d` (carried from `7ec5282`)
- [x] CI green at `250380d`
- [x] Verified at `250380d` (carried from `7ec5282`)

<details>
<summary>Details</summary>

### Approved requirements changed, side by side

### StRS-EDIT-003

- title
  - old: A writer edits the raw Markdown of a block in a framed editor
  - new: A writer edits the raw Markdown of a block in a framed editor
- description
  - old: When a writer clicks a rendered block in edit mode, the Studio SHALL open a framed editor on that block's raw Markdown, in place of the block, with the caret at the clicked word, the line range of the text, its keys and Done and Cancel buttons, and for a block that comes from an included file open the include directive of the edited document instead.
  - new: When a writer clicks a rendered block in edit mode, Markdown OKF Studio SHALL open a framed editor on the raw Markdown of the block in its place, with the caret at the clicked word, the line range, the keys and Done and Cancel buttons, or on the include directive of the edited document for an included block.
- user_need
  - old: As a writer, I click a paragraph, heading, list, admonition, code block or image in the preview and edit its Markdown right there, see exactly which lines of the file I am editing, how to finish and how to abandon, and never change an included file by accident.
  - new: A writer needs to click a paragraph, heading, list, admonition, code block or image in the preview and edit its Markdown there, to see which lines of the file are edited and how to finish or abandon, and never to change an included file by accident, so that fixing a sentence takes one click.
- approved_by gaetan@xeberon.net, approved_at 2026-12-16T19:22:24+01:00

### StRS-EDIT-006

- title
  - old: A writer adds blocks and starts an empty document from the preview
  - new: A writer adds blocks and starts an empty document from the preview
- description
  - old: When a writer clicks the insert point after a block in edit mode, or opens the preview of a document with no body in edit mode and uses the Start writing button or the Enter key, the Studio SHALL open an empty editor at that place and insert the typed text as a new block with one blank line on each side. When a writer types in a blank-line block of edit mode, the Studio SHALL write the typed text in place of that one blank line and keep the other blank lines around it, adding a blank line before or after the text only where Markdown needs one to separate it from a neighbouring block.
  - new: When a writer types text at an insert point, in an empty document or on a blank-line block in edit mode, Markdown OKF Studio SHALL write it as a new block with one blank line on each side, or in place of that one blank line, adding a blank line only where Markdown needs one to separate it.
- user_need
  - old: As a writer, I add a paragraph, a list or a heading between two blocks, or after the last one, and I open an empty file, or a file with only metadata, and start writing from the preview, without opening the text editor.
  - new: A writer needs to add a paragraph, a list or a heading between two blocks or after the last one, and to open an empty file, or a file with only metadata, and start writing from the preview, so that the text editor is never needed.
- approved_by gaetan@xeberon.net, approved_at 2026-12-16T19:22:24+01:00

### StRS-EDIT-009

- title
  - old: Preview edits land exactly, in one undo step, keep line endings, or are refused with a reason
  - new: A writer's preview edits land exactly or are refused with a reason
- description
  - old: When a writer's edit, move, cut or paste reaches the file, the Studio SHALL change exactly the lines the writer meant as one undo step with the line endings of the document and of the block kept, or refuse it with a reason the writer can read and leave the file and the clipboard as they were.
  - new: When a writer's edit, move, cut or paste reaches the file, Markdown OKF Studio SHALL change exactly the lines the writer meant as one undo step with the line endings of the document and of the block kept, or refuse it with a reason the writer can read and leave the file and the clipboard as they were.
- user_need
  - old: As a writer, I trust that every change I make from the preview lands on the lines I meant, reverts with one undo and keeps the line endings of my document, or is refused with a reason, never landing on the wrong text; I am told why when an edit, move or paste cannot be done, and my document and clipboard are left untouched.
  - new: A writer needs every change made from the preview to land on the lines meant, revert with one undo and keep the line endings of the document, or to be refused with a reason, so that nothing lands on the wrong text, the writer is told why an edit, move or paste cannot be done, and the document and the clipboard stay untouched.
- approved_by gaetan@xeberon.net, approved_at 2026-12-16T19:22:24+01:00

### StRS-EDIT-015

- title
  - old: A writer runs any palette command from an accessible slash menu
  - new: A writer runs any palette command from an accessible slash menu
- description
  - old: When a writer types a slash at the start of a line or after a space in a block text box, or in a table cell editor, the Studio SHALL open a menu of the commands of the palette for the current mode, narrow them as the writer types, run the chosen command from the keyboard or the mouse, and keep the menu visible next to the caret inside the pane and announced to assistive technology.
  - new: When a writer types a slash at the start of a line or after a space in a block text box or table cell editor, Markdown OKF Studio SHALL open a menu of the current mode's commands, narrow it as the writer types, run the chosen one, and keep it visible next to the caret and announced to assistive technology.
- user_need
  - old: As a writer, I get a command menu from the slash without it getting in the way of ordinary text such as paths, URLs and code, type a few letters after the slash and press Enter to run a command without leaving the keyboard, see the menu where I type with a screen reader telling me what it offers, and in a table cell am offered only commands that can live in a cell.
  - new: A writer needs a command menu from the slash that stays out of the way of ordinary text such as paths, URLs and code, to type a few letters after the slash and press Enter to run a command, to see the menu where typing with a screen reader telling what it offers, and in a table cell to be offered only commands that can live in a cell, so that writing never leaves the keyboard.
- approved_by gaetan@xeberon.net, approved_at 2026-12-16T19:22:24+01:00


### Titles, old and new

| Id | Old title | New title |
| --- | --- | --- |
| StRS-EDIT-001 | A writer toggles task checkboxes from the preview | A writer toggles task checkboxes from the preview |
| StRS-EDIT-002 | A writer switches edit mode and finds it as left | A writer switches edit mode and finds it as left |
| StRS-EDIT-003 | A writer edits the raw Markdown of a block in a framed editor | A writer edits the raw Markdown of a block in a framed editor |
| StRS-EDIT-004 | Typed text is saved, survives updates and is never lost on leaving | A writer never loses text typed in a block editor |
| StRS-EDIT-005 | A writer types and moves between blocks with text editor keys | A writer types and moves between blocks with text editor keys |
| StRS-EDIT-006 | A writer adds blocks and starts an empty document from the preview | A writer adds blocks and starts an empty document from the preview |
| StRS-EDIT-007 | A writer reorders blocks with arrows, keys and selections | A writer reorders blocks with arrows, keys and selections |
| StRS-EDIT-008 | A writer selects blocks and copies, cuts and pastes them as Markdown | A writer selects blocks and copies, cuts and pastes them as Markdown |
| StRS-EDIT-009 | Preview edits land exactly, in one undo step, keep line endings, or are refused with a reason | A writer's preview edits land exactly or are refused with a reason |
| StRS-EDIT-010 | A reader copies a selection as the exact Markdown under it | A reader copies a selection as the exact Markdown under it |
| StRS-EDIT-011 | A writer chooses which palette buttons are offered | A writer chooses which palette buttons are offered |
| StRS-EDIT-012 | While a writer edits a block, the palette stays in reach, appears softly and keeps the editor open | A writer edits a block with the palette in reach and the editor open |
| StRS-EDIT-013 | A writer inserts links, images, figures, tables, colours and emoji through pickers | A writer inserts links, images, figures, tables and emoji with pickers |
| StRS-EDIT-014 | A writer picks labels, documents, citations and code languages from host lists, with feedback | A writer picks labels, documents, citations and code languages |
| StRS-EDIT-015 | A writer runs any palette command from an accessible slash menu | A writer runs any palette command from an accessible slash menu |
| StRS-EDIT-016 | A writer pastes screenshots and rich text safely as Markdown | A writer pastes screenshots and rich text safely as Markdown |
| StRS-EDIT-017 | A writer formats text with buttons and shortcuts | A writer formats text with buttons and shortcuts |
| StRS-EDIT-018 | A writer inserts GitHub Flavored Markdown constructs | A writer inserts GitHub Flavored Markdown constructs |
| StRS-EDIT-019 | A writer inserts MyST constructs | A writer inserts MyST constructs |
| SwRS-EDIT-001 | Clicking a checkbox toggles one source character | Clicking a checkbox toggles one source character |
| SwRS-EDIT-002 | The Edit button turns edit mode on and off and tidies up on exit | The Edit button turns edit mode on and off and tidies up on exit |
| SwRS-EDIT-003 | Edit-mode text box follows VS Code undo, redo, select-all and delete-line key bindings | Edit-mode text boxes follow the VS Code editing key bindings |
| SwRS-EDIT-004 | Arrow keys, Enter and Escape drive block editing without the mouse | Arrow keys, Enter and Escape drive block editing without the mouse |
| SwRS-EDIT-005 | A click or Enter on a mapped block opens its editor | A click or Enter on a mapped block opens its editor |
| SwRS-EDIT-006 | The hover outline shows what a click would edit | The hover outline shows what a click would edit |
| SwRS-EDIT-007 | The editor opens with the caret at the clicked word | The editor opens with the caret at the clicked word |
| SwRS-EDIT-008 | The status line shows the lines and keys, with Done and Cancel beside it | The editor frame shows lines and keys, with Done and Cancel beside it |
| SwRS-EDIT-009 | One edit at a time: an open editor blocks other edits, opens and refreshes | One edit at a time: an open editor blocks competing actions |
| SwRS-EDIT-010 | Typing is autosaved as the smallest single replacement | Typing is autosaved as the smallest single replacement |
| SwRS-EDIT-011 | Done, Cmd/Ctrl+Enter or leaving the text box commits the edit | Done, Cmd/Ctrl+Enter or leaving the text box commits the edit |
| SwRS-EDIT-012 | Cancel and Escape restore the saved text, or close the editor during a final save | Cancel and Escape close the editor and restore the saved text |
| SwRS-EDIT-013 | Every host source edit is one undo step, renders once and reports a failed apply | A source edit made for the preview is one undo step and renders once |
| SwRS-EDIT-014 | Tab, Shift+Tab and Enter indent and continue lists, quotes and fences | Tab, Shift+Tab and Enter indent and continue lists, quotes and fences |
| SwRS-EDIT-015 | Marker keys wrap a selection; Home, End, select-all and undo stay in the text box | Keys in the editor text box wrap, move the caret and undo natively |
| SwRS-EDIT-016 | Arrow keys at the edges open the previous or next block | Arrow keys at the edges open the previous or next block |
| SwRS-EDIT-017 | Edit mode places an insert point with a plus button after every body block | Edit mode places a plus-button insert point after every body block |
| SwRS-EDIT-018 | The host inserts a new block with clean blank lines | The host inserts a new block with clean blank lines |
| SwRS-EDIT-019 | An empty body offers one Start writing button | An empty body offers one Start writing button |
| SwRS-EDIT-020 | The up and down arrows of an insert point move its block | The up and down arrows of an insert point move its block |
| SwRS-EDIT-021 | The host swaps two blocks in one edit and keeps their separators | The host swaps two blocks in one edit and keeps their separators |
| SwRS-EDIT-022 | Moves and clipboard edits are refused for ranges that do not match the document | The host refuses moves and clipboard edits for mismatched ranges |
| SwRS-EDIT-023 | An included block is never moved, cut, copied, selected or pasted after | An included block is refused by moves, clipboard edits and selection |
| SwRS-EDIT-024 | Alt+Up and Alt+Down move the focused block, also from the text box | Alt+Up and Alt+Down move the focused block, also from the text box |
| SwRS-EDIT-025 | Shift+click and Shift+Arrow select a run of blocks | Shift+click and Shift+Arrow select a run of body blocks |
| SwRS-EDIT-026 | A block selection survives saves and is cleared by patches | A block selection survives saves and is cleared by patches |
| SwRS-EDIT-027 | A block selection moves as a whole | A block selection moves as a whole |
| SwRS-EDIT-028 | Cmd/Ctrl+C copies the exact Markdown of the selected blocks | Cmd/Ctrl+C copies the exact Markdown of the selected blocks |
| SwRS-EDIT-029 | Cut removes the selected blocks with one blank separator | Cut removes the selected blocks and leaves one blank separator |
| SwRS-EDIT-030 | Paste inserts the clipboard as new blocks after the selection or insert point | Paste inserts clipboard blocks after the selection or insert point |
| SwRS-EDIT-031 | The host holds an open block edit and ends it when the block changes | The host holds an open block edit until its final save or close |
| SwRS-EDIT-032 | Page updates wait while an inline editor is open | Page updates wait while an inline editor is open |
| SwRS-EDIT-033 | Open editors are saved before the page hides or leaves the document | Open editors are saved before the page hides or leaves the document |
| SwRS-EDIT-034 | A refused open or save keeps the typed text and says why | A refused open or save keeps the typed text and says why |
| SwRS-EDIT-035 | Opening, saving and closing an editor keep the reading position | Opening, saving and closing an editor keep the reading position |
| SwRS-EDIT-036 | Preview edits keep the line endings of the document | Preview edits keep the line endings of the document |
| SwRS-EDIT-037 | Start writing is the keyboard selection of an empty document | Start writing is the keyboard selection of an empty document |
| SwRS-EDIT-038 | Right and Left move the block selection down and up the structure | Right and Left move the block selection down and up the structure |
| SwRS-EDIT-039 | A block editor that opens late leaves the focus in a field that took it | A late-opening editor leaves the focus in the field that took it |
| SwRS-EDIT-040 | The host refuses a block edit whose first line is blank | The host refuses a block edit whose first line is blank |
| SwRS-EDIT-041 | A block editor in a grid card widens the card and keeps the palette above a readable text box | A block editor in a card keeps the card wide enough for its text box |
| SwRS-EDIT-042 | The host ignores a malformed block-editing message and changes nothing | The host ignores a malformed block-editing message and changes nothing |
| SwRS-EDIT-043 | A card title or option opens on its own line | A card title or option opens on its own line |
| SwRS-EDIT-044 | A one-line editor commits on Enter and ignores Tab | A one-line editor commits on Enter and ignores Tab |
| SwRS-EDIT-045 | List item handle reorders an item among its siblings in edit mode | List item handle reorders an item among its siblings in edit mode |
| SwRS-EDIT-046 | A block editor left without a change, or whose final save writes nothing, always closes | A block editor left without a change closes and writes nothing |
| SwRS-EDIT-047 | An emptied top-level block or list item is deleted with its separator when the writer commits it | An emptied block or list item is deleted with its separator |
| SwRS-EDIT-048 | Delete block deletes the blocks of a selection with one separator in one undo step | A block selection is deleted with one separator in one undo step |
| SwRS-EDIT-049 | Edit mode shows each shown blank line as a blank-line block | Edit mode shows each blank line as a blank-line block |
| SwRS-EDIT-050 | A blank-line block takes the arrows, Enter and a click | A blank-line block takes the arrows, Enter and a click |
| SwRS-EDIT-051 | Typing or pasting in a blank-line block writes the text in place of that blank line | Typing or pasting in a blank-line block replaces that blank line |
| SwRS-EDIT-052 | Removing a blank-line block removes that one blank line | Removing a blank-line block removes that one blank line |
| SwRS-EDIT-053 | Every final save of a block or cell editor ends | Every final save of a block or cell editor ends |
| SwRS-EDIT-054 | The host gives the page the source text of the render it shows | The page holds the source text of the render it shows |
| SwRS-EDIT-055 | The raw copy takes over a native selection except where the browser's copy must stay | A copied native selection puts the source text on the clipboard |
| SwRS-EDIT-056 | Each edge of a copied selection maps to a character of the source and the cut is verbatim | A copied selection is the source cut verbatim between its two edges |
| SwRS-EDIT-057 | A copied selection gives the source of generated content and included blocks whole | A copied selection gives generated and included content as source |
| SwRS-EDIT-058 | Select all and copy gives the whole source exactly | Select all and copy gives the whole source exactly |
| SwRS-EDIT-059 | A copied selection never holds interface chrome nor the text of an old-side card | A copied selection leaves out interface chrome and old-side cards |
| SwRS-EDIT-060 | The raw copy puts Markdown as plain text and the rendered selection as HTML | A copy sets plain text to Markdown and HTML to the rendered selection |
| SwRS-EDIT-061 | The raw copy balances its edges only when the opt-in setting is on | The raw copy balances its edges only when the opt-in setting is on |
| SwRS-EDIT-062 | An inline construct cut by an edge is balanced with its delimiters | An inline construct cut by an edge is balanced with its delimiters |
| SwRS-EDIT-063 | A container cut by an edge is balanced with its opening and closing lines | A container cut by an edge is balanced with its framing lines |
| SwRS-EDIT-064 | A code block cut by an edge is balanced with its fences | A code block cut by an edge is balanced with its fences |
| SwRS-EDIT-065 | A table cut by an edge is copied as whole rows or as one cell | A table cut by an edge is copied as whole rows or as one cell |
| SwRS-EDIT-066 | A list item cut by an edge keeps its marker and a shifted indentation | A list item cut by an edge keeps its marker and shifted indent |
| SwRS-EDIT-067 | A heading cut by an edge keeps its marker or its underline | A heading cut by an edge keeps its marker or its underline |
| SwRS-EDIT-068 | A definition, an HTML block or a footnote cut by an edge is balanced | A definition, an HTML block or a footnote cut by an edge is balanced |
| SwRS-EDIT-069 | An edge the alignment cannot place snaps to its whole element | An edge the alignment cannot place snaps to its whole element |
| SwRS-EDIT-070 | The block actions bar follows the pointer without a sibling hover rule | The actions bar of the block under the pointer is shown |
| SwRS-EDIT-071 | An edit too big to save from the preview is refused with a message | An edit too big to save from the preview is refused with a message |
| SwRS-EDIT-072 | The palette mode decides the button sets, in registry order | The palette mode decides the button sets, in registry order |
| SwRS-EDIT-073 | Every edit bar button shows the slide-in tooltip | Every edit bar button shows the slide-in tooltip |
| SwRS-EDIT-074 | The Table of contents action inserts a [TOC] marker | The Table of contents action inserts a [TOC] marker |
| SwRS-EDIT-075 | Files dropped from the Explorer become links or images at the drop point | Files dropped from the Explorer become links or images |
| SwRS-EDIT-076 | Cmd/Ctrl+Shift+M reaches the mode select and Escape or Enter returns to the text | A key chord moves focus to the palette mode select and back |
| SwRS-EDIT-077 | The palette is a toolbar above the editor that sticks over a tall editor | The palette sits above the editor and sticks over a tall one |
| SwRS-EDIT-078 | Palette popovers open in the frame, one at a time, and Escape or typing closes them | A palette popover opens in the frame and closes on Escape or typing |
| SwRS-EDIT-079 | Leaving the frame from a palette control saves once and a press keeps the text box focus | A palette control press keeps the focus, leaving the frame saves once |
| SwRS-EDIT-080 | A palette action edits in one undo step or leaves the text unchanged and says why | A palette action edits in one undo step or leaves the text as is |
| SwRS-EDIT-081 | The Heading list sets the heading level of the touched lines | The Heading list sets the heading level of the touched lines |
| SwRS-EDIT-082 | Horizontal rule puts three dashes between blank lines | Horizontal rule puts three dashes between blank lines |
| SwRS-EDIT-083 | The Code block list wraps lines in a fence of a highlighted language | The Code block list wraps lines in a fence of a highlighted language |
| SwRS-EDIT-084 | The Colour picker wraps the selection in a safe colour span | The Colour picker wraps the selection in a safe colour span |
| SwRS-EDIT-085 | The Colour code button edits a colour code at the caret | The Colour code button edits a colour code at the caret |
| SwRS-EDIT-086 | The Emoji picker filters and inserts one pictograph | The Emoji picker filters and inserts one pictograph |
| SwRS-EDIT-087 | The Table button opens a 9 by 9 size grid and inserts a table of the chosen size | The Table button opens a size grid and inserts a table of that size |
| SwRS-EDIT-088 | Cmd or Ctrl with B, I or K runs Bold, Italic or Link on the platform's command key | Cmd or Ctrl with B, I or K runs Bold, Italic or Link |
| SwRS-EDIT-089 | The Link button opens a labelled link panel prefilled from the selection | The Link button opens a link panel prefilled from the selection |
| SwRS-EDIT-090 | The link panel writes a safe inline Markdown link | The link panel writes a safe inline Markdown link |
| SwRS-EDIT-091 | The Image button inserts or replaces an image reference | The Image button inserts or replaces an image reference |
| SwRS-EDIT-092 | Thread surrounds the block with thread markers and writes a thread block below it | The Thread button starts a comment thread around a block |
| SwRS-EDIT-093 | Alert inserts a GitHub alert and offers its type list | The Alert button inserts a GitHub alert and offers its types |
| SwRS-EDIT-094 | Collapsible wraps the touched lines in a details element with a summary | The Collapsible button wraps lines in a details element |
| SwRS-EDIT-095 | Footnote adds a numbered reference and an empty definition at the end | The Footnote button adds a numbered reference and an empty definition |
| SwRS-EDIT-096 | Admonition wraps lines in a colon fence of a chosen type | The Admonition button wraps lines in a colon fence of a type |
| SwRS-EDIT-097 | Definition list makes the selection a term with a definition | The Definition list button adds a definition under the selection |
| SwRS-EDIT-098 | Math wraps the selection in an inline, display or aligned equation | The Math button writes the selection as inline or display math |
| SwRS-EDIT-099 | Label writes one label line above the block | The Label button writes a label line above the block |
| SwRS-EDIT-100 | Reference and Citation open a filterable list filled by the host | The Reference and Citation buttons open a filterable list |
| SwRS-EDIT-101 | A chosen label is written as a ref role | A chosen label is written as a MyST reference |
| SwRS-EDIT-102 | Document link picks a Markdown file and writes a doc role | The Document link button writes a link to a picked Markdown file |
| SwRS-EDIT-103 | A chosen bibliography key is written as a cite role | A chosen bibliography key is written as a citation |
| SwRS-EDIT-104 | Figure writes a figure directive for a picked image | The Figure button writes a figure for a picked image |
| SwRS-EDIT-105 | The figure form edits the options of a figure and checks them | The figure form edits the options of a figure and checks them |
| SwRS-EDIT-106 | Apply rewrites the figure directive in one minimal edit | Applying the figure form rewrites the directive in one edit |
| SwRS-EDIT-107 | The host lists the label targets of the document | The host lists the label targets of the document |
| SwRS-EDIT-108 | The host scans nearby bibliography files for citation keys within bounds | The host lists citation keys from nearby bibliography files |
| SwRS-EDIT-109 | The host image picker answers a path relative to the document | The host image picker answers a path relative to the document |
| SwRS-EDIT-110 | The host saves a pasted image next to the document under a name it chooses | The host saves a pasted image next to the document |
| SwRS-EDIT-111 | A pasted image is sent to the host and its name inserted on its own paragraph | A pasted image is saved by the host and inserted as a paragraph |
| SwRS-EDIT-112 | Pasted rich text is converted by the host and replaces the selection in one step | Pasted rich text is converted to Markdown by the host |
| SwRS-EDIT-113 | Pasted HTML becomes the matching Markdown | Pasted HTML becomes the matching Markdown |
| SwRS-EDIT-114 | Pasted HTML never brings active content | Pasted HTML never brings active content |
| SwRS-EDIT-115 | A slash opens the slash menu only where a command is meant | A slash opens the slash menu only where a command is meant |
| SwRS-EDIT-116 | The slash menu lists the palette commands of the mode and scope | The slash menu lists the palette commands of the mode and scope |
| SwRS-EDIT-117 | The slash query ranks matches and leaves loose matches to the text | The slash query ranks matches and leaves loose matches to the text |
| SwRS-EDIT-118 | Keys and clicks drive the slash menu and run the lit command | Keys and clicks drive the slash menu and run the lit command |
| SwRS-EDIT-119 | The slash menu is an announced listbox of text-only rows | The slash menu is an announced listbox of text-only rows |
| SwRS-EDIT-120 | The slash menu stays next to the caret inside the viewport | The slash menu stays next to the caret inside the viewport |
| SwRS-EDIT-121 | Slash commands have short alternative names | Slash commands have short alternative names |
| SwRS-EDIT-122 | A pasted URL becomes a link, an autolink or an image in the block text box | A pasted URL becomes a link, an autolink or an image |
| SwRS-EDIT-123 | Cmd or Ctrl with the slash key toggles a plain HTML comment on the touched lines | Cmd or Ctrl with slash toggles an HTML comment on the touched lines |
| SwRS-EDIT-124 | Caret on an alert or admonition type lists the types | The type list opens when the caret is on an alert or admonition type |
| SwRS-EDIT-125 | Card form inserts a MyST card | The Card form writes a MyST card after the selection |
| SwRS-EDIT-126 | Grid form inserts a MyST grid of cards | The Grid form writes a MyST grid of cards after the selection |
| SwRS-EDIT-127 | The Code-block button edits a MyST code-block directive in a form | The Code-block button edits a MyST code-block directive in a form |
| SwRS-EDIT-128 | Every syntax the preview renders can be inserted from the slash menu | Every syntax the preview renders can be inserted from the slash menu |
| SwRS-EDIT-129 | Inline marker buttons toggle their markers around the selection | Inline marker buttons toggle their markers around the selection |
| SwRS-EDIT-130 | Line-prefix buttons toggle their prefix on the touched lines | Line-prefix buttons toggle their prefix on the touched lines |
| SwRS-EDIT-131 | Starter blocks insert a chart, a diagram or content tabs | Starter blocks insert a chart, a diagram or content tabs |
| SwRS-EDIT-132 | The page does not follow an editor scroll caused by an edit | The page does not follow an editor scroll caused by an edit |
| SwRS-EDIT-133 | The Horizontal rule button is drawn as three dashes | The Horizontal rule button is drawn as three dashes |
| SwRS-EDIT-134 | (new) | A click near a horizontal rule opens its editor |
| SwRS-EDIT-135 | (new) | A change to an open block outside the preview ends its edit |
| SwRS-EDIT-136 | (new) | Edit mode shows a move handle beside each list item |
| SwRS-EDIT-137 | (new) | The Edit figure button opens the form of a hovered figure |

The old and new statements of every requirement are in the comments of this pull request.

</details>
