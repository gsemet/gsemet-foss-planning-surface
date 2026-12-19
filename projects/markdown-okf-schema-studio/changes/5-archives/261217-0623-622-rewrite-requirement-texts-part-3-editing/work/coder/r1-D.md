# Round 1, part D: StRS of `editing` (EDIT-001..019)

## Checklist

- Title, description, user_need, section order, title == heading, description == Normative behavior, intent last sentence == user_need on 19 StRS: done
- Approved StRS (EDIT-003, 006, 009, 015) reworded, `approved_by` / `approved_at` / `verified.at` set: done
- StRS-EDIT-006 (old BLOCK-011) is exactly one SHALL: done
- Rationale of SwRS-BLOCK-047 (new SwRS-MDOKFSTUDIO-EDIT-011) moved: done, see below
- `check_requirement_wording.py requirements`, lines under `strs/editing/`: 0 warnings
- `okfreq validate requirements --project-root .`: 0 errors; the 41 warnings are W2 "Broken cross-link" in SwRS files (not mine)
- No SwRS, log, src or test file touched; no Links block touched by hand

## Rationale of SwRS-BLOCK-047

SwRS-BLOCK-047 is now SwRS-MDOKFSTUDIO-EDIT-011 (mapping). Its "Rationale" (owner decision 2026-10-29: a window blur commits
and closes the open editor, by design) went to `### Rationale and constraints` of
**StRS-MDOKFSTUDIO-EDIT-004** (old StRS-BLOCK-006), not EDIT-014 (old PALETTE-013): the behaviour is "leaving the
text box commits the edit", the use case of EDIT-004 ("never lost on leaving"); PALETTE-013 is about pickers and host
lists. The bullet cites SwRS-MDOKFSTUDIO-EDIT-011. The SwRS coder keeps one line in that SwRS's Verification notes citing StRS-MDOKFSTUDIO-EDIT-004.
SwRS-EDIT-011 still carried its Rationale section when read (the other coder removes it).

## Old title -> new title, approved requirements changed, Main-path citations

See the generated tables below (source: scratch/r1d_tables.txt).

| StRS | Old title | New title |
| --- | --- | --- |
| EDIT-001 | A writer toggles task checkboxes from the preview | A writer toggles task checkboxes from the preview |
| EDIT-002 | A writer switches edit mode and finds it as left | A writer switches edit mode and finds it as left |
| EDIT-003 | A writer edits the raw Markdown of a block in a framed editor | A writer edits the raw Markdown of a block in a framed editor |
| EDIT-004 | Typed text is saved, survives updates and is never lost on leaving | A writer never loses text typed in a block editor |
| EDIT-005 | A writer types and moves between blocks with text editor keys | A writer types and moves between blocks with text editor keys |
| EDIT-006 | A writer adds blocks and starts an empty document from the preview | A writer adds blocks and starts an empty document from the preview |
| EDIT-007 | A writer reorders blocks with arrows, keys and selections | A writer reorders blocks with arrows, keys and selections |
| EDIT-008 | A writer selects blocks and copies, cuts and pastes them as Markdown | A writer selects blocks and copies, cuts and pastes them as Markdown |
| EDIT-009 | Preview edits land exactly, in one undo step, keep line endings, or are refused with a reason | A writer's preview edits land exactly or are refused with a reason |
| EDIT-010 | A reader copies a selection as the exact Markdown under it | A reader copies a selection as the exact Markdown under it |
| EDIT-011 | A writer chooses which palette buttons are offered | A writer chooses which palette buttons are offered |
| EDIT-012 | While a writer edits a block, the palette stays in reach, appears softly and keeps the editor open | A writer edits a block with the palette in reach and the editor open |
| EDIT-013 | A writer inserts links, images, figures, tables, colours and emoji through pickers | A writer inserts links, images, figures, tables and emoji with pickers |
| EDIT-014 | A writer picks labels, documents, citations and code languages from host lists, with feedback | A writer picks labels, documents, citations and code languages |
| EDIT-015 | A writer runs any palette command from an accessible slash menu | A writer runs any palette command from an accessible slash menu |
| EDIT-016 | A writer pastes screenshots and rich text safely as Markdown | A writer pastes screenshots and rich text safely as Markdown |
| EDIT-017 | A writer formats text with buttons and shortcuts | A writer formats text with buttons and shortcuts |
| EDIT-018 | A writer inserts GitHub Flavored Markdown constructs | A writer inserts GitHub Flavored Markdown constructs |
| EDIT-019 | A writer inserts MyST constructs | A writer inserts MyST constructs |

## Approved requirements changed

### StRS-MDOKFSTUDIO-EDIT-003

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

### StRS-MDOKFSTUDIO-EDIT-006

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

### StRS-MDOKFSTUDIO-EDIT-009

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

### StRS-MDOKFSTUDIO-EDIT-015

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

## Main-path citations

- EDIT-001: EDIT-001, EDIT-009, EDIT-013
- EDIT-002: EDIT-002
- EDIT-003: EDIT-005, EDIT-006, EDIT-007, EDIT-008
- EDIT-004: EDIT-010, EDIT-011, EDIT-012, EDIT-013, EDIT-032, EDIT-033, EDIT-034, EDIT-053
- EDIT-005: EDIT-003, EDIT-014, EDIT-015, EDIT-016
- EDIT-006: EDIT-017, EDIT-018, EDIT-019, EDIT-037, EDIT-049, EDIT-051, EDIT-052
- EDIT-007: EDIT-013, EDIT-020, EDIT-021, EDIT-022, EDIT-023, EDIT-024, EDIT-027, EDIT-045
- EDIT-008: EDIT-023, EDIT-025, EDIT-026, EDIT-028, EDIT-029, EDIT-030
- EDIT-009: EDIT-010, EDIT-013, EDIT-022, EDIT-023, EDIT-029, EDIT-030, EDIT-034, EDIT-036
- EDIT-010: EDIT-054, EDIT-055, EDIT-056, EDIT-057, EDIT-058, EDIT-059, EDIT-060, EDIT-061, EDIT-062, EDIT-063, EDIT-064, EDIT-065, EDIT-066, EDIT-067, EDIT-068, EDIT-069
- EDIT-011: EDIT-072, EDIT-076
- EDIT-012: EDIT-011, EDIT-077, EDIT-078, EDIT-079
- EDIT-013: EDIT-084, EDIT-091, EDIT-109
- EDIT-014: EDIT-083, EDIT-100, EDIT-101, EDIT-107
- EDIT-015: EDIT-115, EDIT-116, EDIT-117, EDIT-118, EDIT-121
- EDIT-016: EDIT-110, EDIT-111, EDIT-112, EDIT-113, EDIT-114
- EDIT-017: EDIT-072, EDIT-080, EDIT-129
- EDIT-018: EDIT-080, EDIT-093
- EDIT-019: EDIT-080, EDIT-096

## Meaning corrected

(Not on an approved StRS.)
- StRS-EDIT-002: the user need said "never offered editing in a preview that cannot change the file", while the Rationale
  says every preview, a read-only file included, keeps its Edit button and a write is refused with a reason. The user need
  now says what the intent sentence said and the code does: told when VS Code holds the file read-only.
- StRS-EDIT-011: the frontmatter description named three sets (strict Markdown, GFM, MyST); the body, Rationale and Main
  path say four (Strict, GFM, MyST, Full). Description now names four.
- StRS-EDIT-012: the frontmatter description said "visible", the body "in reach"; the body (reconciled) wins.
- StRS-EDIT-016: the user need omitted the URL paste and file drop that the Normative text already covers; added to the user need.

None of the four approved StRS needed a meaning correction.

## Known issues

None found in the StRS.

## Requirements in the wrong scope

StRS-EDIT-010 (copy of a selection as raw Markdown, a reader's use case on the rendered page) may belong to `preview`,
as the spec says for the raw-copy SwRS; left in place. StRS-EDIT-001 (task checkbox toggle, moved from gfm by the restructure) reads as editing: fine.

## Points for the Driver / other parts

- StRS-EDIT-011's user need keeps a second actor, "a maintainer" (sets the palette mode all writers start with); the
  glossary reserves the maintainer to `delivery`. Kept because the spec says a second actor stays. Owner may prefer "a writer".
- StRS-EDIT-010 had no Use case diagram; a small sequence diagram was added to follow the "Structure" rule.
- StRS-EDIT-009 and 004 titles were not actor-first noun phrases; now "A writer's preview edits land exactly or are refused
  with a reason" and "A writer never loses text typed in a block editor".
- Approved StRS stamps: approved_by gaetan@xeberon.net (owner_email of requirements/config.yml), approved_at (and the generated
  verified.at) 2026-12-16T19:22:24+01:00.
- Main paths cite no scenario fragment (`#S<n>`), only SwRS ids with a kind in parentheses; a SwRS split by another coder
  needs the path lines above updated (list in "Main-path citations"). The kinds written there (nominal, boundary, refusal)
  were left untouched.
- Details moved from descriptions to Rationale: EDIT-004 (post-Done Cancel behaviour), 006 (insert point, Start writing,
  Enter, blank-line block), 012 (tall text box, narrow pane, save on leave), 014 (host lists, bounded time), 015 (keyboard or mouse,
  inside the pane), 016 (own paragraph, safe conversion, URL, drop point, undo step).
- The throwaway generator lives in scratch/r1d_gen.py (not part of the change).
