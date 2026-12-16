## Summary

The requirements of the `frontmatter`, `preview`, `tables` and `trust` scopes still carried long titles, statements with several SHALLs, implementation details (setting keys, message names, pixels, milliseconds) and first-person user needs. They now follow the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, refusals and boundaries as scenarios, and implementation details in the verification notes. Nothing the extension does changes.

## Deliverables

- The wording check (`scripts/check_requirement_wording.py`) reports 0 warnings in the four scopes (189 at the base); the other scopes' counts are unchanged (409 warnings left, all in other scopes).
- 15 SwRS that held two behaviours are split into 15 new SwRS, with their markers moved: frontmatter 035 to 037, preview 070 to 075, tables 028 to 030, trust 023 to 025. Each pair relates to each other and the parent StRS of each cite the new part in their Main paths.
- Every `tables` SwRS names the table form it covers.
- The per-requirement tables (old and new title and statement, where each extra clause went, each SwRS read for splitting, uncovered scenarios, meaning corrected, known issues, requirements in the wrong scope) are posted as comments on this pull request, one per scope.

## Changes

- Requirement files of the four scopes (StRS and SwRS), the generated Links blocks and indexes, and one dated entry in `requirements/tiers/log.md`.
- Marker lines, comments and test titles that cite a split id move with it (`src/`, `test/`, `docs/security-evidence.md`); no code, assertion, setting or UI changes.
- `test/core/render/incrementalCorpus.ts`: the SwRS-TABLE-022 entry of `REAL_SPLITTABLE_FILES` now points to a frozen copy of its previous text, `test/fixtures/incremental-render/long-requirement.md`. The rewritten SwRS body (15,957 characters, 16,495 before) is shorter than the 16,384 characters the incremental renderer needs to split it; no repository Markdown file other than SwRS-PREVIEW-022 (16,665 characters, was 16,639) qualifies. Assertions are unchanged.

## Impacts

No visual or behavioural change.

## Blast radius

Grade: 1. Documentation and marker lines only; `git revert` restores the previous texts.

### Approved requirements changed

Five approved StRS are reworded, form only, with the owner's agreement ("yes, form only"). `approved_by` and `approved_at` are set. The owner's review is to be requested before the merge.

<details><summary>Old and new text of the five StRS</summary>

#### StRS-MDOKFSTUDIO-PREVIEW-001

- Title
  - old: A reader reads a faithful rendering of any document
  - new: A reader reads a faithful rendering of any document
- Description
  - old: When a writer opens or edits a Markdown file, the Studio SHALL show a rendered preview of its content beside the editor that follows each edit and displays text in any script and direction readably inside the preview column.
  - new: When a writer opens or edits a Markdown file, Markdown OKF Studio SHALL show a rendered preview of its content beside the editor that follows each edit and displays text in any script and direction readably inside the preview column.
- User need
  - old: Writers need to read their Markdown as formatted text, at any length, in any script and direction, while they type.
  - new: A writer needs to read their Markdown as formatted text, at any length and in any script and direction, while they type, so that they see the document as a reader will.

#### StRS-MDOKFSTUDIO-PREVIEW-004

- Title
  - old: The preview never scrolls sideways and wide content scrolls in its box
  - new: A reader never scrolls the preview page sideways
- Description
  - old: When a document holds wide content, long words or long URLs, the Studio SHALL keep the preview page free of sideways scrolling in every width mode, theme and pane width, letting a table wider than the pane scroll sideways inside its own box.
  - new: When a document holds wide content, long words or long URLs, Markdown OKF Studio SHALL keep the preview page free of sideways scrolling in every width mode, theme and pane width, and let a table wider than the pane scroll sideways inside its own box.
- User need
  - old: As a reader, I never have to scroll the whole page sideways to read a document, whatever its content, theme or the size of the pane; I reach every column of a wide table without the page moving, I can tell there is more to scroll to, and short identifiers stay readable.
  - new: A reader needs to read a document, whatever its content, theme or pane size, without scrolling the whole page sideways, to reach every column of a wide table without the page moving, to tell that there is more to scroll to and to find short identifiers readable, so that the page stays still while they read.

#### StRS-MDOKFSTUDIO-PREVIEW-005

- Title
  - old: A reader chooses how wide the text column is
  - new: A reader chooses how wide the text column is
- Description
  - old: When a writer or team sets the maximum width of the text column or a reader presses the Width button, the Studio SHALL limit and centre the column of every preview to that width, cycle between Margin, Auto and Full width modes, remember the mode for the workspace, and follow later changes of the setting.
  - new: When a writer sets the maximum width of the text column or a reader presses the Width button, Markdown OKF Studio SHALL limit and centre the column of every preview to that width, cycle between Margin, Auto and Full width modes, remember the mode for the workspace, and follow later changes of the setting.
- User need
  - old: As a writer or team, I choose how wide the text column is, from a narrow measure to the whole pane, and every open preview follows; as a reader, I switch between a narrow reading column, a column that lets wide content out, and the full pane with one button, the choice is still there when I come back, I see wide tables, pictures and diagrams in full in Auto when the pane has room, and I can rely on Margin to keep everything in a readable column and on Full width to use the whole pane.
  - new: A reader needs to switch with one button between a narrow reading column, a column that lets wide content out and the full pane, to find the choice again on coming back, to see wide tables, pictures and diagrams in full in Auto when the pane has room, and to rely on Margin for a readable column and on Full width for the whole pane, and a writer needs to choose how wide the text column is, from a narrow measure to the whole pane, so that every open preview follows.

#### StRS-MDOKFSTUDIO-TABLE-001

- Title
  - old: A writer edits a table cell in place and never loses the text
  - new: A writer edits a table cell in place and never loses the text
- Description
  - old: When a writer in edit mode clicks a cell of a pipe table, the Studio SHALL open an editor for the raw Markdown of that cell inside the cell, growing the cell to fit while the table keeps its layout, save the text shortly after typing stops, keep every change when the writer moves to another cell, commit on Enter, Done or leaving the cell, drop the text on Escape or Cancel, and save the typed text before the preview leaves the document.
  - new: When a writer in edit mode clicks a cell of a pipe table, Markdown OKF Studio SHALL open an editor for the raw Markdown of that cell inside the cell, keep every change, and save the typed text before the preview leaves the document.
- User need
  - old: As a writer, I click a table cell in edit mode and edit its Markdown right where it is, without the table moving or the other columns changing width; I move between cells without losing a change; I finish a cell with Enter, with Done or by clicking elsewhere; I press Escape or Cancel and the cell goes back to what it was; I follow a link, press Back or switch tab and my text is in the document; and I am told why when a cell could not be opened or saved.
  - new: A writer needs to edit a table cell right where it is shown, without losing a change, so that the table keeps its layout and the text always reaches the document.

#### StRS-MDOKFSTUDIO-TRUST-007

- Title
  - old: The extension collects no data and makes no network call of its own
  - new: A writer's text stays local, with no data collected or sent
- Description
  - old: The extension SHALL collect no data and make no network call of its own.
  - new: Markdown OKF Studio SHALL collect no data and make no network call of its own.
- User need
  - old: As a user, I rely on the extension to collect no data and make no network call of its own, so that what I write stays on my machine.
  - new: A writer needs the extension to collect no data and make no network call of its own, so that what the writer writes stays on the machine.

Content added or moved beyond form:
- StRS-TRUST-007 gained a "Use case diagram" section (a flowchart: Writer, Extension, no data collected, no network call); Main paths unchanged in meaning.
- StRS-TABLE-001 moved six clauses from its statement to Rationale and constraints (cell grows to fit while the table keeps its layout; saved shortly after typing stops; commit on Enter, Done or leaving the cell; drop on Escape or Cancel; move between cells without losing a change; the reasons shown when a cell cannot be opened or saved). The user need keeps the core and the old first-person need text moved into the rationale bullets. Related titles in its Links follow the renamed SwRS.
- StRS-PREVIEW-001 and PREVIEW-004 gained Main path Option steps for the split SwRS (PREVIEW-070, 071 and 073 respectively); PREVIEW-004 also got a new title ("A reader never scrolls the preview page sideways"), the wide-table clause moved from its title to its description.
- StRS-PREVIEW-005: "writer or team" became "writer".

</details>

### Known gaps

- SwRS-PREVIEW-031 still states its two percentage limits in the statement; they are user-visible limits, not pixel or millisecond values, and are left for the next pass.
- The wording check stays advisory here; the other nine scopes keep their warnings (409 warnings) for the later parts of the rewrite.
- A few requirements seem to belong to another scope and stay where they are, listed in the scope comments.

## Test plan

- [ ] New or changed tests (they fail on the previous code): none; no behaviour change, one test input moved (see Changes)
- [x] Requirements: SwRS reworded and split, markers moved, `just requirements-update` run
- [x] Changelog: no user-facing change
- [x] Local gates: wording check, `just requirements-lint`, `just check-markers`, `okfreq validate --check-links`, `just requirements-ids-check`, `incrementalSanitizeCorpus` test
- [x] Review: approved at 5b3923c (carried from 282452d)
- [x] CI green at 5b3923c

🤖 Generated with [Claude Code](https://claude.com/claude-code)
