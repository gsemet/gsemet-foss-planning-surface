# QA result

Head `76eab682b` of `main`, real VS Code 1.151.0 on Windows 11, isolated profile, extension loaded
from a detached worktree. Command output: [evidence/output.md](evidence/output.md); inputs:
`evidence/fixtures/`; scripts: `evidence/scripts/` (`launch.mjs`, then `q.mjs <worktree> <step>`).

Findings 1 is the one serious defect (data loss). Findings 2 to 7 are for the owner: fix the code
or the doc, now or as a CR.

## Findings

- **Serious, data loss. Without a schema, a text property is read as YAML.** Steps: open a document
  whose front matter has `title: Release notes` and no schema, turn edit mode on, click the title,
  type `Fix for bug #12`, press Enter. Expected: the title holds what was typed. Actual: the file
  says `title: Fix for bug`, with no message. Same path: `Step 1: install` becomes a nested object,
  `[draft] Ann` becomes a `|` block, and `"1.0"` edited to `2.0` becomes the number `2`. With a
  schema the text is kept. The user guide says YAML editors are for arrays and objects;
  `SwRS-MDOKFSTUDIO-FM-024` and `FM-025` describe a YAML editor for fields without a schema.
  [Screenshot](evidence/10-fm-hash.png), [file after](evidence/fm-after.md).
- **The page stays old after a tab switch with a block editor open.** Steps: edit a paragraph, type,
  click another editor tab, come back. Expected: the page shows the new text. Actual: it shows the
  old text (still after 6 s), the tab is unsaved, and a click on the block says "The preview is
  stale. Refresh it before editing this block." The typed text is in the document (Ctrl+S saves it,
  Refresh shows it), so a reader may think it is lost and type it again. Reproduced on two files.
  [Screenshot](evidence/39-stale-tab.png).
- **Ctrl+S writes a property value the schema has just refused.** Steps: field `count` with
  `maximum: 10`, open it, type `99`, press Enter (refused: "Schema validation failed: must be <=
  10"), press Ctrl+S. Expected: nothing written, as after Enter (`SwRS-MDOKFSTUDIO-FM-027`).
  Actual: `count: 99` is written; the table then marks it as an error.
  [Screenshot](evidence/31-maximum.png).
- **Any change on disk by another tool makes the open block editor unsaveable.** Steps: open a
  paragraph editor, type, let another program append a paragraph at the end of the file, press Done.
  Expected (editing guide: a change outside the edited block leaves the editor open): the text is
  saved. Actual: "The preview is stale. Reopen the block before saving."; the user must copy the
  text, cancel and reopen. Nothing is lost or overwritten. The guide speaks of the text editor:
  typing there closes and saves the block editor first, so both changes survive.
  [Screenshot](evidence/16-external-change-refused.png).
- **Doc: Fold button row.** [folding.md](https://github.com/gsemet/markdown-okf-schema-studio/blob/main/docs/user/folding.md)
  says "the Fold button in the fifth row". Actual: the toolbar has four rows and Fold is in the
  third.
- **Doc: table of contents button.** [settings.md](https://github.com/gsemet/markdown-okf-schema-studio/blob/main/docs/user/settings.md)
  says the "TOC button next to" the Width button. Actual: it is on the fourth row, Width on the
  third.
- **A missing `{include}` is not named as missing.** Steps: a document with
  ```` ```{include} missing.md ````. Expected: a message that the file is not found. Actual: the
  page shows the directive text, and the status region reads "The staged resource does not exist or
  is not a regular file." (with the host document's path) and "Directive {include} is not available
  outside a full build." Read from the status region, not checked on screen.

## Covered, no defect seen

- **Rendering:** CommonMark and GFM, task lists, radio choices, tables, footnotes, math, MyST
  admonitions, version notes, tab sets, grid cards, list-table, dropdown, definition list,
  code-block options, figure, references, include, toctree, `[TOC]`, HTML comments and `<details>`.
- **Diagrams:** Mermaid, PlantUML and Vega-Lite fences; Mermaid and PlantUML files; Excalidraw and
  draw.io files; a broken Mermaid source; editing a Mermaid label in the drawing.
- **Toolbar and reading:** the four themes, three widths, table of contents, fold all and one
  section (button, command, Ctrl+Alt+[), find and replace all, Back/Next buttons' disabled state,
  incoming-change bars and side-by-side, Export to HTML (rendered the file: no script, no remote
  reference, no comment).
- **Editing:** paragraph, cell, list item, admonition body; Ctrl+B/I/E, link panel; slash menu
  (`/note`, `/chart`); undo, redo, Escape; Ctrl+S with an editor open; block cut and paste; rows and
  columns added and a column moved; list item moved by its handle; keyboard block navigation.
- **Properties:** add and remove a field; schema table, enum, descriptions, diagnostics, linked-file
  preview; Sphinx `conf.py` warnings.
- **Review:** comment on a paragraph, list item, table cell, code, alert and diagram box; reply,
  resolve, delete; Ctrl+Alt+M.
- **VS Code:** Open With association, source and Studio split pair, Open Preview to Side with live
  update, Open as Text, Open in Studio at This Line, a link to another document; settings
  `hiddenComments` and `propertiesTable`.

## Not covered

- Restricted Mode and files outside the workspace, the Agents window, reload of the window.
- Image paste and URL paste, rich paste, spreadsheet cells, file drop, the image picker, emoji and
  colour pickers, figure form, citations.
- Drag by mouse (rows, columns, items, properties), table row move.
- Comments on an image frame or a PlantUML element, orphaned comments, the old `.comments.json`.
- Scroll synchronisation, Anchor, Back/Next after following links, zoom effect, sticky headings.
- Charts from data files, Vega (non Lite), PlantUML Java engine and includes.
- Most settings, large documents and performance, high contrast, screen reader, macOS and Linux.
- The embed package, the Copilot canvas, the two agent skills.

## Note

The cut, copy and paste checks used the system clipboard, so its earlier content was replaced.
