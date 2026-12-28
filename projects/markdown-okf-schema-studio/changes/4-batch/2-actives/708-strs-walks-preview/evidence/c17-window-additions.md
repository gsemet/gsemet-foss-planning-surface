# C17: what the change adds to the simulated window and to the walk bench

The walks of PREVIEW-001 S1, 015 S1, 016 S1, 017 S1 and 017 S2 run over
`test/walks/vscodeWindow.ts`. `test/walks/bench.ts` still has no text editor: no cursor, selection,
scroll or undo.

## Window (`test/walks/vscodeWindow.ts`)

| Addition | What it does | Real-window test that shows VS Code doing the same |
|---|---|---|
| `undo(file)` (with the list of typed texts) | removes the last typed text and announces the change with the undo reason | `test/integration/updateGlow.test.ts`: an undo of the typing glows |
| `controls.enableApplyEdit()` at install | an edit made in the preview reaches the document of the text editor | `test/integration/previewHistory.test.ts` |

The window has no new rule of its own about following, pairing or scrolling.

## Bench (`test/walks/bench.ts`), not part of the window

- `settings` at opening and `setSetting`: the user's settings, and their change event.
- `deleteTyped`: removes the text `typeInEditor` typed last (a document edit, as `typeInEditor`).
- `reopen(file?)`: the tab is closed (panel disposed, page closed) and a preview opened in the same
  workspace.
- `answerSaveDialog(file)`: the file the user names in the next save dialog.
- `host.edits`: a count of the edits applied to the documents (read only), counted in the document
  store's `applyEdits`.
