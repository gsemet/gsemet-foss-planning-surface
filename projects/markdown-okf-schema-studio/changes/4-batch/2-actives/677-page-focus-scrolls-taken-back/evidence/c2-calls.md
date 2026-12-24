# CR-677, C2: every `focus()` call at head

List: `grep -rnE "\.focus(\?\.)?\(" src/page` on the worktree of the change. "Moves" is the verdict of
the C1 run (`c1-focus-run.md`, line numbers of the base there).

## Through `ownScroll` (section 2), each "moves" in C1

| call at head | action |
|---|---|
| `features/checkboxes.ts:258` | radio group, arrow, Home, End |
| `features/frontmatterListEditor.ts:60` | the one helper `focusKeepingScroll`; its 8 callers are the 8 calls of the base: move by handle, drop, neighbour of a removed empty item, end of drag, remove button, Enter, Add item, `focus()` of the list editor |
| `modules/tabs.ts:79` | tab set, arrow, Home, End |
| `modules/codeCopy.ts:224` | Shift+Tab from the Copy button back to the block |
| `modules/inlineThread.ts:108` | Reply with an empty box |

## Given back with `preventScroll: true` (section 3), each "moves" in C1

| call at head | action |
|---|---|
| `modules/findBar.ts:651` | closing the find bar |
| `features/hostDialogs.ts:101` | closing a confirmation or picker |

## Unchanged, with the reason

| calls at head | reason |
|---|---|
| every other call that already passes `preventScroll: true` (`blankLines`, `blockMoves`, `blockSelectionView`, `checkboxes.ts:273`, `editorChrome`, `frontmatterMenu`, `listItemMove`, `pageInput`, `scrollCore`, `structuralNavigationView`, `tableRowMove`, `textControls`, `codeBlockPanel`, `directivePanel`, `editPalette`, `editPalettePopovers`, `figurePanel`, `linkPanel`) | the browser does not scroll; out of scope |
| `features/frontmatterValueEditor.ts:325` (`listEditor?.focus()`) | not a DOM focus: it ends in the list editor's helper above |
| `features/hostDialogs.ts:134`, `:135`, `:154`, `:236` | fixed backdrop, C1: does not move |
| `modules/codeCopy.ts:221` (Tab to the button) | fixed position inside the window, C1: does not move |
| `modules/commentCompose.ts:351`, `:366`, `:593` | fixed box, C1: does not move |
| `modules/commentThreads.ts:369`, `:375` | fixed popover, C1: does not move |
| `modules/findBar.ts:588`, `:632`, `:672` | fixed bar, C1: does not move |
| `modules/labelRename.ts:161` | fixed box, C1: does not move |
| `modules/tocColumn.ts:183` | fixed rail, C1: does not move |

The diff of `src/page` changes no call of the last table.
