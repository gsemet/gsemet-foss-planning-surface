# Keep local paths out of what is copied, dragged or exported

## 1. Goal

What a user copies, drags or exports from the preview no longer tells where the document is on their
disk, nor their account name. To ship before release 1.19.0.

There is no `02-answers.md`. The given decisions are: fix it before 1.19.0, and check every copy,
drag and export. Section 6 lists the choices this specification proposes beyond the raw copy.

## 2. What was found

Read on `origin/main` `1b846272`. "Tried" means run in Chromium or Node on a small sample, not in a
VS Code window.

The page holds a local path in four places:

| Place | Value |
| --- | --- |
| `data-sphinx-source-file` | Path of the document |
| `data-sphinx-preview-document` | Address of the document (`file:///…`) |
| `data-plantuml-base` | Path of a PlantUML file, or of an included document |
| `src`, `srcset` and other resource addresses of a local image | In VS Code, a webview address that holds the path of the image |

| Way out | Carries a path today |
| --- | --- |
| Raw copy, `text/html` (`renderedHtml` in `src/page/features/rawCopy.ts`) | Yes, all four |
| Copy left to the browser: source text not there yet, an edge in the old side of a card, a selection in chrome only, an active block selection | Yes: the browser keeps the attributes (tried with a drag, which writes the same kind of HTML) |
| Drag of selected text | Yes (tried) |
| Drag of an image | Yes, in `text/html` and in `text/uri-list` (tried) |
| HTML export | Yes, `data-plantuml-base` only (tried); the other three are already removed or embedded |
| Raw copy `text/plain`, copy and cut of blocks, Copy of a code block, copy of unsaved text | No: they write Markdown or code only |
| Drag handles of rows, columns and list items | No: they write a fixed word |

What needs the attributes inside the page: block mapping, edit mode, scroll sync and the PlantUML
includes (`mappedBlocks.ts`, `pageInput.ts`, `runtime.ts`, `plantumlDiagram.ts`). Pasting back does
not: `src/core/paste/htmlToMarkdown.ts` reads no `data-*` attribute. So the page keeps them, and
they are removed on the way out.

## 3. What changes

### 3.1 One cleaning rule for HTML that leaves the page

In `src/page/features/rawCopy.ts`, `renderedHtml` also cleans the cloned selection, never the live page:

- Remove every `data-*` attribute, after the existing chrome rules, which read some of them. A list
  of names would miss the next attribute added.
- On every element but `a`, remove `src`, `srcset`, `poster`, `data`, `href` and `xlink:href` unless
  the value is a `data:` address or starts with `#`. A local image keeps its `alt`. Its address
  does not work outside VS Code, so nothing usable is lost.
- Links keep their `href` as today.

### 3.2 Copy

- **Raw copy**: uses the cleaned HTML. `text/plain` is unchanged.
- **Copies left to the browser**: when the selection is not collapsed, touches the content and is
  not in a text control or an open editor, the page sets `text/plain` to `selection.toString()` and
  `text/html` to the cleaned HTML, and cancels the native copy. The text is the shown text, as now.
- Text controls, open editors and selections outside the content stay the browser's own.
- The HTML never holds the old side of a card, as the raw copy already does.

### 3.3 Drag

A `dragstart` listener on the document, for a drag of selected content or of an image:

- it sets `text/html` to the cleaned HTML;
- it clears `text/uri-list` when an image is dragged, alone or in a link (tried with an image alone:
  the drop then receives neither the address nor the attributes);
- it leaves alone the elements with `draggable="true"` (the handles), a drag another listener
  cancelled, and drags from a text control.

### 3.4 HTML export

Add `data-plantuml-base` to `REMOVED_ATTRIBUTES` in `src/core/export/exportContent.ts`.

### 3.5 Pasting back into Studio

Text and formatting paste as before. A copied local image used to paste as a link to its webview
address, which wrote the path into the document; it now pastes as its alternative text.

### 3.6 Requirements and CHANGELOG

- `SwRS-MDOKFSTUDIO-EDIT-060`: a scenario saying that the copied HTML holds no local path.
- `SwRS-MDOKFSTUDIO-EDIT-055`, S2: the cases of 3.2 give the shown text and the cleaned HTML instead
  of the browser's native copy.
- `SwRS-MDOKFSTUDIO-PREVIEW-068`: the exported file holds no local path added by Studio.
- One new SwRS of the scope `editing`, under `StRS-MDOKFSTUDIO-EDIT-010`, for the drag. The StRS text
  does not change.
- `just requirements-update` and a dated entry in `requirements/tiers/log.md`.
- A `fix` line in the CHANGELOG, in plain words: copied or dragged content carried the path of the
  document, and an exported page with a PlantUML file carried the path of that file. A page exported
  before must be exported again.

## 4. Out of scope

- Removing the paths from the live page or changing the messages between the page and the host.
- A path the author wrote in the Markdown: it is their content and stays.
- Embedding local images in a copy, and the `href` of copied links.
- What was already pasted or exported.

## 5. Evidence

Tests use an invented folder or a temporary one, and a failure message never prints a real path.

- **C1**: a Chromium test builds a page with the real page builder, holding a paragraph, a table, a
  local image and a PlantUML diagram read from a file. The live page holds the document's path; the
  `text/html` of a raw copy of everything holds neither the path of the folder (plain, URL-encoded,
  with either slash) nor any `data-*` attribute. The test fails without the fix.
- **C2**: the same check for each case of 3.2 now taken by the page; `text/plain` equals the
  selected text. A copy in a text control is still native.
- **C3**: the same check with a real mouse drag of selected text and of the local image, reading
  `text/html` and `text/uri-list` on drop. Row, column and list item handles still move their item.
- **C4**: a test in `test/core/export/htmlExport.test.ts` exports a diagram with
  `data-plantuml-base` and finds no such attribute; it fails without the fix.
- **C5**: pasting the copied HTML into the block editor gives the same Markdown as before for text,
  bold, a list and a table, and the alternative text for a local image.
- **C6**: after a copy and a drag, the live page still has its attributes and a click on a block
  still opens its editor.
- **C7**: the existing raw copy tests pass, changed only where they expect a native copy in a case
  of 3.2 (`test/page/runtimeRawCopy.test.ts`, `test/visual/capture_raw_copy.py`).
- **C8**: in a real VS Code window, `test/integration/realInput/rawCopy.ts` still passes: run the
  heavy CI jobs on the branch, since a pull request does not run them.
- **C9**: `just check` passes once on the rebased head, and the pull request CI is green at that commit.

A new Chromium test file is added to the list of `test:breakout` in `package.json`, or it does not run.

## 6. Questions for the Chief of Staff

1. **Are the browser's copies, the drags and the export in this change?** Recommended: yes, as
   written. They leak the same kind of path, and the export leak is in files people share. If the
   release needs the smallest change, keep 3.1, the raw copy of 3.2 and 3.4, and move the rest to its
   own change.
2. **Is it right that a local image leaves as its alternative text only?** Recommended: yes. Keeping
   the picture would need its bytes at the moment of the copy, which the page does not have.
