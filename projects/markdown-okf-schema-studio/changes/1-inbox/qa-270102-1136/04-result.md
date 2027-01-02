# QA result

Head `76eab682b` of `main`, real VS Code on Windows 11, isolated profile, extension built
(`npm run bundle`) from a detached worktree. Scope: Area 1 of the "Not covered" list of
`qa-270102-1037` (editing input and history). Command output: [evidence/output.md](evidence/output.md);
inputs: `evidence/fixtures/`; scripts: `evidence/scripts/`.

## Findings

- **Dragging several files writes only the first.** Steps: edit mode, no editor open, select three
  files in the Explorer (an image, a Markdown file, a CSV), drag them onto the page with Shift.
  Expected (editing guide: "one link per file"; `SwRS-MDOKFSTUDIO-EDIT-075`): one new block with
  three links. Actual: only `![blue](assets/blue.png)` is written, with no message. VS Code puts
  only the first file in `text/uri-list` and all three in `ResourceURLs`; the page reads the second
  list only when the first is empty. [Screenshot](evidence/drop-three-files.png). The drag was
  driven by CDP with the drag data VS Code itself produced.
- **A file dropped on the lower half of a paragraph lands before it.** Steps: drag a file with Shift
  over a one-line paragraph, pointer at 80% of its height, drop. Expected (`EDIT-075`, first
  scenario): written after the paragraph. Actual: marker and new block are above it. The page takes
  the nearest bar top, and the bar below a paragraph is at the top of the next one: on a one-line
  paragraph only about the last fifth of its height gives "after".
- **Replace stays stuck on a match it cannot replace.** Steps: a document whose front matter title
  holds the searched word, `Ctrl+F`, type the word, open Replace, press Enter or the Replace button.
  Expected (find guide: such matches are skipped): the next replaceable match is replaced. Actual:
  nothing changes and the count stays `1 of 12`, however often it is pressed; only Next gets past
  it. Replace all works. [Screenshot](evidence/replace-stuck-front-matter.png).
- **A spreadsheet cell with a line break is split over two rows.** Steps: open a table cell, paste
  tab-separated text holding a quoted two-line value, as Excel and Sheets copy it (`beta`, tab,
  `"two<newline>lines"`, tab, `y`). Expected: one row, the value in one cell. Actual: rows
  `| beta | "two |` and `| lines" | y |`, quotes kept, later values shifted. One Ctrl+Z restores.
  `SwRS-MDOKFSTUDIO-TABLE-020` does not mention quoted values. Tested with the text put on the
  clipboard by a script, not copied from Excel.
- **Ctrl+Shift+V does nothing in a block editor.** Steps: open a paragraph, copy an address or
  words, press Ctrl+Shift+V. Expected (editing guide: "Cmd/Ctrl+Shift+V pastes plain text" and
  "pastes the address as it is"): the text is inserted. Actual: nothing. The page receives the key
  with its default already prevented and no paste event follows, while Ctrl+V works and
  Ctrl+Shift+V works in VS Code's own inputs. Keys were sent by automation.
- **Rich text with a heading or list, pasted at the end of a paragraph, is glued to it.** Steps:
  open `Alpha paragraph.`, End, paste rich text holding a heading and a list. Expected: the heading
  starts a new block, as a pasted screenshot does. Actual: `Alpha paragraph.## Head`, so the
  heading is lost. `SwRS-MDOKFSTUDIO-EDIT-112` says the selection is replaced by the Markdown and
  says nothing about block breaks: owner's call.
- **The Figure form writes a path with a space that Sphinx reads differently.** Steps: Figure button
  or Browse, pick `my green.png`. Expected: a `{figure}` that Studio and Sphinx both show. Actual:
  `{figure} assets/my green.png` (as `SwRS-MDOKFSTUDIO-EDIT-104` states). Studio shows it; Sphinx
  with MyST warns `image file not readable: mygreen.png`.

## Covered, no defect seen

- Image paste: saved as `image.png`, `image-1.png`, own paragraph, alt text selected.
- URL paste: autolink, image, link over a selection, other schemes and inside code left plain.
- Rich paste: marks, lists, quote, table, code; script and `javascript:` links dropped; one undo.
- Spreadsheet paste of plain values: cells filled, columns and rows added, one undo and redo.
- File drop: one file with a space in its name and its first heading as text, one undo.
- Image picker: cancel, name with spaces, replace the image at the caret, outside workspace refused.
- Emoji filter, keys, undo and redo; colour swatch, hex, invalid hex, background, Remove.
- Figure form: width refusal, Browse, Apply, untouched options kept, undo and redo, Figure on a
  plain paragraph then Escape.
- Citations: list from a `.bib`, filter by key and by title, Escape, undo.
- Find and replace: case, whole word, regex and its error, Replace all in one undo, `$1` and `$&`,
  link address kept, replace disabled with its reason while an editor is open.
- Incoming-change bars: changed, added and removed blocks, table, list item, front matter field,
  tooltip, one-block diff and Escape, Side-by-side, Diff off and on, unsaved edit, edit mode,
  cleared by a commit.
- Undo and redo: three block edits back and forth, Ctrl+Y and Ctrl+Shift+Z, inside a text box,
  block move, checkbox, a property field.

## Not covered

- Paste of rich text, cells or a bitmap copied from the real source applications (Word, Excel,
  Google Docs, a screenshot tool): none was driven; the clipboard was filled by a script.
- The native Windows file dialog of the image picker: automation cannot drive it, so VS Code's
  simple dialog (`files.simpleDialog.enable`) was used.
- A file dragged with a physical mouse: a native OS drag blocks the automated window, so CDP drag
  events carried VS Code's own drag data.
- macOS keys: Windows machine.

## Note

The clipboard held text only; it was saved before the run and restored after it.
