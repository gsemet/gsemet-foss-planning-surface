# C5: what the walks and acceptances simulate

## Search

Run at the root of the worktree:

```sh
grep -nE 'postMessage|onDidReceiveMessage|renderHook|activate\(|manager\.|\.session\b|showSaveDialog|showOpenDialog|showQuickPick|showInputBox|showInformationMessage|stub|dispatchEvent|__studio|acquireVsCodeApi|executeCommand' \
  test/walks/preview.test.ts test/shared/previewPageFacts.ts test/integration/acceptance/previewWalk.ts \
  test/integration/acceptance/{rendering-core,layout-width,theme-zoom,toolbar-navigation}.acceptance.ts
```

Result: no page message, render hook, activation, manager or session call, and no stubbed dialog.
The only hits are three real VS Code commands in the acceptances
(`workbench.action.focusActiveEditorGroup`, and `workbench.action.files.revert` twice, to clean up
what a path typed).

Reads that use a test entry point of the extension, none of which drives it:

- the existing `waitForShownPreview` of `test/integration/acceptance/support.ts` reads the state of
  the active preview to wait for it;
- the 017 S1 acceptance (scroll suite) reads that state to wait for the refreshed preview;
- the 002 S1 acceptance (`projectFeatures.test.ts`) reads the rendered page from the host, as the
  test it completes already did, then reads the page the writer sees.

The acceptance of 012 S1 (`findInPreview.test.ts`) existed before this change and is not part of the
27 new ones; it activates the extension at its start.

## Simulated inputs of the 27 walks

Each walk opens its preview (`openWalk`, or the "Open Preview" command in the simulated window).
Clicks, key presses, mouse wheel, `fill` and hover are Playwright input in the page.

| Path | Inputs |
|---|---|
| 001 S1 (window) | file opened, Open Preview, cursor moved, typing, undo |
| 001 S2 | none after opening |
| 002 S1 | none after opening |
| 003 S1 | typing, deletion of the typed text, typing |
| 003 S2 | none after opening |
| 004 S1 | hover, wheel |
| 004 S2 | pane width, Theme and Width presses |
| 005 S1 | setting set before opening, wheel, Width presses, preview closed and opened again |
| 005 S2 | pane width, setting changed |
| 006 S1 | Edit press, pane width, toolbar chevron |
| 006 S2 | pane width, Edit press, click on the first block, toolbar chevron, Width press |
| 007 S1 | wheel, Theme presses |
| 007 S2 | Theme presses, reduced-motion preference |
| 008 S1 | Theme presses, preview closed and another document opened |
| 009 S1 | pane width, Zoom in, preview closed and opened again |
| 010 S1 | toolbar chevron, preview closed and opened again |
| 011 S1 | heading chevron, typing, Refresh |
| 012 S1 | click, Ctrl+F, typing in the find field, Enter, Replace toggle, replacement, Replace all |
| 013 S1 | wheel |
| 013 S2 | wheel, setting changed |
| 014 S1 | contents button, contents entry |
| 015 S1 (window) | Open Preview, wheel, Edit press, click on a block, typing in the block editor, Ctrl+click on a link, Back |
| 016 S1 (window) | Open Preview, wheel, link click |
| 016 S2 | link click |
| 017 S1 (window) | setting set before opening, Open Preview, text editor scrolled, Anchor press, wheel, Refresh |
| 017 S2 (window) | Open Preview, setting changed, cursor moved, typing |
| 018 S1 | Theme, Width, heading chevron, file named in the save dialog, Export |

The walks only read the page otherwise (`evaluate`), with three observers that record and change
nothing: updated blocks, motion, and the toolbar hint (`addInitScript`).

## Simulated input of the acceptances

One: PREVIEW-007 S2 sets the system's reduced-motion preference with Playwright's `emulateMedia`
(decision walks-preview-Q3). Everything else is real VS Code: its editor, its commands, its settings
and, for 018 S1, its own save dialog (`files.simpleDialog.enable`).
