# CR-677: raw results of focus-run.cjs

- commit: a5db4e55e4b0d6f50fa705dd29d338fbbafb5664 (src/ untouched)
- Chromium: 160.0.8195.19 (headless, --disable-smooth-scrolling, window 800x600)
- script: evidence/focus-run.cjs

| scenario | call | element, place before | scrollY before -> after | moves | rest; reported | with a height change: rest (control) | taken back |
|---|---|---|---|---|---|---|---|
| radio: ArrowDown, next option above the window | features/checkboxes.ts:258 | span.myst-radio, above | 1600 -> 55 | yes | 55; reported | 55 (55); features/checkboxes.ts:258 1600->55; pending 1, lost 36 px above; reported yes (control yes) | no |
| radio: ArrowUp, previous option below the window | features/checkboxes.ts:258 | span.myst-radio, below | 100 -> 509 | yes | 509; reported | 509 (509); features/checkboxes.ts:258 100->509; pending 1, lost 36 px not above; reported yes (control yes) | no |
| radio: End, last option below the window | features/checkboxes.ts:258 | span.myst-radio, below | 100 -> 761 | yes | 761; reported | 761 (761); features/checkboxes.ts:258 100->761; pending 1, lost 36 px not above; reported yes (control yes) | no |
| radio: Home, first option above the window | features/checkboxes.ts:258 | span.myst-radio, above | 1800 -> 30 | yes | 30; reported | 30 (30); features/checkboxes.ts:258 1800->30; pending 1, lost 36 px above; reported yes (control yes) | no |
| list: field opened by a click, its cell partly above the window (focus()) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above | 1811 -> 201 | yes | 201; reported | 0 (0); features/frontmatterListEditor.ts:60 1539->0; pending 1, lost 178 px above; reported yes (control yes) | no |
| list: field opened by Enter on its focused cell, then scrolled away (focus()) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above | 900 -> 201 | yes | 201; reported | 0 (0); features/frontmatterListEditor.ts:60 900->0; pending 1, lost 178 px above; reported yes (control yes) | no |
| list: save refused after the reader scrolled away (focusControl -> focus()) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above | 1700 -> 201 | yes | 201; reported | 0 (0); features/frontmatterListEditor.ts:60 1700->0; pending 1, lost 306 px above; reported yes (control yes) | no |
| list: ArrowDown on a handle scrolled away (moveItem) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above | 1500 -> 379 | yes | 379; reported | 32 (32); features/frontmatterListEditor.ts:60 1500->32; pending 1, lost 346 px above; reported yes (control yes) | no |
| list: ArrowUp on a handle below the window (moveItem) | note | the list editor closed | | | | | |
| list: ArrowUp on a handle below the window (moveItem) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above, not focused | 300 -> 300 | no | 271; not reported [] |  |  |
| list: drag, page scrolled up, dropped on the item at the window's bottom (dropItem) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, partly | 638 -> 664 | yes | 664; reported | 664 (664); features/frontmatterListEditor.ts:60 638->664, features/frontmatterListEditor.ts:60 664->664; pending 1, lost 36 px not above; reported yes (control yes) | no |
| list: drag, page scrolled up, dropped on the item at the window's bottom (dropItem) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, inside | 664 -> 664 | no | 664; reported |  |  |
| list: drag, page scrolled, released outside the list (dragend) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above | 1605 -> 521 | yes | 521; reported | 174 (174); features/frontmatterListEditor.ts:60 1605->174; pending 1, lost 346 px above; reported yes (control yes) | no |
| list: Backspace on an empty item scrolled away (focusNeighbour) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above | 1500 -> 485 | yes | 485; reported | 139 (139); features/frontmatterListEditor.ts:60 1500->139; pending 1, lost 382 px above; reported yes (control yes) | no |
| list: Enter on an empty last item scrolled away (focusNeighbour) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, below | 100 -> 1552 | yes | 1552; reported | 1552 (1552); features/frontmatterListEditor.ts:60 100->1552; pending 1, lost 72 px not above; reported yes (control yes) | no |
| list: remove button clicked, next item below the window (remove) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, below | 595 -> 912 | yes | 912; reported | 912 (912); features/frontmatterListEditor.ts:60 595->912; pending 1, lost 72 px not above; reported yes (control yes) | no |
| list: Enter in an item scrolled away (new item) | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, above | 1500 -> 379 | yes | 379; reported | 32 (32); features/frontmatterListEditor.ts:60 1500->32; pending 1, lost 311 px above; reported yes (control yes) | no |
| list: Add item button focused, scrolled away, pressed | features/frontmatterListEditor.ts:60 | input.okf-list-editor-input, below | 300 -> 1623 | yes | 1623; reported | 1623 (1623); features/frontmatterListEditor.ts:60 300->1623; pending 1, lost 1 px not above; reported yes (control yes) | no |
| tabs: ArrowRight with the tab bar above the window | modules/tabs.ts:79 | button.myst-tab, above | 622 -> 40 | yes | 40; reported | 40 (40); modules/tabs.ts:79 622->40; pending 1, lost 0 px above; reported yes (control yes) | no |
| tabs: End with the tab bar above the window | modules/tabs.ts:79 | button.myst-tab, above | 622 -> 40 | yes | 40; reported | 40 (40); modules/tabs.ts:79 622->40; pending 1, lost 36 px above; reported yes (control yes) | no |
| tabs: Home with the tab bar above the window | modules/tabs.ts:79 | button.myst-tab, above | 622 -> 40 | yes | 40; reported | 40 (40); modules/tabs.ts:79 622->40; pending 1, lost 36 px above; reported yes (control yes) | no |
| code copy: Tab to the button then Shift+Tab, tall block cut by the window's top | modules/codeCopy.ts:224 | pre, partly | 1020 -> 864 | yes | 864; reported | 828 (828); modules/codeCopy.ts:224 1020->828; pending 1, lost 37 px above; reported yes (control yes) | no |
| code copy: Tab to the button then Shift+Tab, short block, 90 px of it left | modules/codeCopy.ts:224 | pre, partly | 404 -> 321 | yes | 321; reported | 284 (284); modules/codeCopy.ts:224 404->284; pending 1, lost 37 px above; reported yes (control yes) | no |
| inline thread: Reply pressed with an empty field above the window | modules/inlineThread.ts:108 | textarea, above | 532 -> 191 | yes | 191; reported | 154 (154); modules/inlineThread.ts:108 532->154; pending 1, lost 36 px above; reported yes (control yes) | no |
| code copy: Tab from the block to its button, the block cut by the window's top | modules/codeCopy.ts:220 | button, inside | 1020 -> 1020 | no | 1020; not scrolled |  |  |
| find bar: opened with Ctrl+F, the page scrolled | modules/findBar.ts:632 | input, inside | 700 -> 700 | no | 700; not scrolled |  |  |
| find bar: Escape, the block that had the focus far above the match | modules/findBar.ts:651 (preventScroll) | code.language-text, above | 1543 -> 1543 | no | 1543; not scrolled |  |  |
| find bar: Close button, the block that had the focus far above the match | modules/findBar.ts:651 (preventScroll) | code.language-text, above | 1543 -> 1543 | no | 1543; not scrolled |  |  |
| find bar: Ctrl+F again from the bar, page scrolled | modules/findBar.ts:588 | input, inside | 1543 -> 1543 | no | 1543; not scrolled |  |  |
| find bar: window focused again with the focus on the page | modules/findBar.ts:672 | input, inside | 1543 -> 1543 | no | 1543; not scrolled |  |  |
| dialog: confirmation closed with Cancel, the focused block above the window | features/hostDialogs.ts:101 (preventScroll) | code.language-text, above | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: confirmation closed with Escape, the focused block above the window | features/hostDialogs.ts:101 (preventScroll) | code.language-text, above | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: confirmation answered, the focused block above the window | features/hostDialogs.ts:101 (preventScroll) | code.language-text, above | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: confirmation replaced by another, the focused block above the window | features/hostDialogs.ts:101 (preventScroll) | code.language-text, above | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: confirmation replaced by another, the focused block above the window | features/hostDialogs.ts:154 | button, inside | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: Tab and Shift+Tab round the dialog's ends | features/hostDialogs.ts:135 | button, inside | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: Tab and Shift+Tab round the dialog's ends | features/hostDialogs.ts:134 | button, inside | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: file picker opened, the focused block above the window | features/hostDialogs.ts:236 | input, inside | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| comment box: opened with Ctrl+Alt+M, the selection scrolled away | modules/commentCompose.ts:593 | textarea, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| comment box: Escape with a draft, page scrolled away (Keep editing focused) | modules/commentCompose.ts:366 | button, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| comment box: Keep editing by Escape, page scrolled away | modules/commentCompose.ts:351 | textarea, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| thread popover: Escape with a typed reply, page scrolled away | modules/commentThreads.ts:369 | button, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| thread popover: Keep editing, page scrolled away | modules/commentThreads.ts:375 | textarea, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| label rename: opened on a label at the window's bottom | modules/labelRename.ts:161 | input, below | 499 -> 499 | no | 499; not scrolled |  |  |
| contents column, 500 px wide window: Escape with the focus on an entry of the rail | modules/tocColumn.ts:183 | div, inside | 900 -> 900 | no | 900; not scrolled |  |  |
