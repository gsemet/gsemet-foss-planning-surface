# CR-677: raw results of focus-run.cjs

- commit: 2ad92058611a341eb5c810e127b5763cb5f01bc6 (src/ untouched)
- Chromium: 160.0.8195.19 (headless, --disable-smooth-scrolling, window 800x600)
- script: evidence/focus-run.cjs

| scenario | call | element, place before | scrollY before -> after | moves | rest; reported | with a height change: rest (control) | taken back |
|---|---|---|---|---|---|---|---|
| radio: ArrowDown, next option above the window | features/checkboxes.ts:254 | span.myst-radio, above | 1600 -> 55 | yes | 55; reported | 1564 (55); features/checkboxes.ts:254 1600->55; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| radio: ArrowUp, previous option below the window | features/checkboxes.ts:254 | span.myst-radio, below | 100 -> 509 | yes | 509; reported | 100 (509); features/checkboxes.ts:254 100->509; pending 1, lost 36 px not above; reported no [] (control yes) | yes |
| radio: End, last option below the window | features/checkboxes.ts:254 | span.myst-radio, below | 100 -> 761 | yes | 761; reported | 100 (761); features/checkboxes.ts:254 100->761; pending 1, lost 36 px not above; reported no [] (control yes) | yes |
| radio: Home, first option above the window | features/checkboxes.ts:254 | span.myst-radio, above | 1800 -> 30 | yes | 30; reported | 1764 (30); features/checkboxes.ts:254 1800->30; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| list: field opened by a click, its cell partly above the window (focus()) | features/frontmatterListEditor.ts:316 | input.okf-list-editor-input, above | 1811 -> 201 | yes | 201; reported | 1539 (0); features/frontmatterListEditor.ts:316 1539->0; pending 1, lost 178 px above; reported no [] (control yes) | yes |
| list: field opened by Enter on its focused cell, then scrolled away (focus()) | features/frontmatterListEditor.ts:316 | input.okf-list-editor-input, above | 900 -> 201 | yes | 201; reported | 900 (0); features/frontmatterListEditor.ts:316 900->0; pending 1, lost 178 px above; reported no [] (control yes) | yes |
| list: save refused after the reader scrolled away (focusControl -> focus()) | ERROR | page.waitForFunction: Timeout 8000ms exceeded. | | | | | |
| list: ArrowDown on a handle scrolled away (moveItem) | features/frontmatterListEditor.ts:126 | input.okf-list-editor-input, above | 1500 -> 379 | yes | 379; reported | 1154 (32); features/frontmatterListEditor.ts:126 1500->32; pending 1, lost 346 px above; reported no [] (control yes) | yes |
| list: ArrowUp on a handle below the window (moveItem) | features/frontmatterListEditor.ts:126 | input.okf-list-editor-input, above, not focused | 300 -> 300 | no | 271; not reported [] |  |  |
| list: drag dropped on an item cut by the window's bottom (dropItem) | features/frontmatterListEditor.ts:175 | input.okf-list-editor-input, inside | 748 -> 748 | no | 748; not scrolled |  |  |
| list: drag dropped on an item cut by the window's bottom (dropItem) | features/frontmatterListEditor.ts:242 | input.okf-list-editor-input, inside | 748 -> 748 | no | 748; not scrolled |  |  |
| list: drag, page scrolled, released outside the list (dragend) | features/frontmatterListEditor.ts:242 | input.okf-list-editor-input, above | 1605 -> 521 | yes | 521; reported | 359 (174); features/frontmatterListEditor.ts:242 1605->174; pending 1, lost 346 px above; reported no [] (control yes) | yes |
| list: Backspace on an empty item scrolled away (focusNeighbour) | features/frontmatterListEditor.ts:191 | input.okf-list-editor-input, above | 1500 -> 485 | yes | 485; reported | 1154 (139); features/frontmatterListEditor.ts:191 1500->139; pending 1, lost 382 px above; reported no [] (control yes) | yes |
| list: Enter on an empty last item scrolled away (focusNeighbour) | features/frontmatterListEditor.ts:191 | input.okf-list-editor-input, below | 100 -> 1552 | yes | 1552; reported | 100 (1552); features/frontmatterListEditor.ts:191 100->1552; pending 1, lost 72 px not above; reported no [] (control yes) | yes |
| list: remove button clicked, next item below the window (remove) | features/frontmatterListEditor.ts:251 | input.okf-list-editor-input, below | 595 -> 912 | yes | 912; reported | 249 (566); features/frontmatterListEditor.ts:251 595->595; pending 1, lost 382 px above; reported no [] (control yes) | yes |
| list: Enter in an item scrolled away (new item) | features/frontmatterListEditor.ts:277 | input.okf-list-editor-input, above | 1500 -> 379 | yes | 379; reported | 1154 (32); features/frontmatterListEditor.ts:277 1500->32; pending 1, lost 311 px above; reported no [] (control yes) | yes |
| list: Add item button focused, scrolled away, pressed | features/frontmatterListEditor.ts:295 | input.okf-list-editor-input, below | 300 -> 1623 | yes | 1623; reported | 300 (1623); features/frontmatterListEditor.ts:295 300->1623; pending 1, lost 1 px not above; reported no [] (control yes) | yes |
| tabs: ArrowRight with the tab bar above the window | modules/tabs.ts:71 | button.myst-tab, above | 622 -> 40 | yes | 658; not reported [] | 622 (622); modules/tabs.ts:71 622->40; pending 1, lost 0 px above; reported no [] (control no []) | no |
| tabs: End with the tab bar above the window | modules/tabs.ts:71 | button.myst-tab, above | 622 -> 40 | yes | 622; not scrolled | 586 (586); modules/tabs.ts:71 622->40; pending 1, lost 36 px above; reported no [] (control no []) | no |
| tabs: Home with the tab bar above the window | modules/tabs.ts:71 | button.myst-tab, above | 622 -> 40 | yes | 622; not scrolled | 586 (586); modules/tabs.ts:71 622->40; pending 1, lost 36 px above; reported no [] (control no []) | no |
| code copy: Tab to the button then Shift+Tab, tall block cut by the window's top | modules/codeCopy.ts:221 | pre, partly | 1020 -> 864 | yes | 864; reported | 984 (828); modules/codeCopy.ts:221 1020->828; pending 1, lost 37 px above; reported no [] (control yes) | yes |
| code copy: Tab to the button then Shift+Tab, short block, 45 px of it left | none | | 449 -> 1273 | | no focus() call | | |
| inline thread: Reply pressed with an empty field above the window | modules/inlineThread.ts:103 | textarea, above | 532 -> 191 | yes | 191; reported | 496 (154); modules/inlineThread.ts:103 532->154; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| find bar: Escape, the block that had the focus far above the match | modules/findBar.ts:649 | code.language-text, above | 1543 -> 41 | yes | 41; reported | 1507 (41); modules/findBar.ts:649 1543->41; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| find bar: Close button, the block that had the focus far above the match | modules/findBar.ts:649 | code.language-text, above | 1543 -> 41 | yes | 41; reported | 1507 (41); modules/findBar.ts:649 1543->41; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| find bar: Ctrl+F again from the bar, page scrolled | modules/findBar.ts:588 | input, inside | 1543 -> 1543 | no | 1543; not scrolled |  |  |
| find bar: window focused again with the focus on the page | modules/findBar.ts:670 | input, inside | 1543 -> 1543 | no | 1543; not scrolled |  |  |
| dialog: confirmation closed with Cancel, the focused block above the window | features/hostDialogs.ts:99 | code.language-text, above | 1500 -> 41 | yes | 41; reported | 1464 (41); features/hostDialogs.ts:99 1500->41; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| dialog: confirmation closed with Escape, the focused block above the window | features/hostDialogs.ts:99 | code.language-text, above | 1500 -> 41 | yes | 41; reported | 1464 (41); features/hostDialogs.ts:99 1500->41; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| dialog: confirmation answered, the focused block above the window | features/hostDialogs.ts:99 | code.language-text, above | 1500 -> 41 | yes | 41; reported | 1464 (41); features/hostDialogs.ts:99 1500->41; pending 1, lost 36 px above; reported no [] (control yes) | yes |
| dialog: Tab and Shift+Tab round the dialog's ends | features/hostDialogs.ts:133 | button, inside | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: Tab and Shift+Tab round the dialog's ends | features/hostDialogs.ts:132 | button, inside | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| dialog: file picker opened, the focused block above the window | features/hostDialogs.ts:234 | input, inside | 1500 -> 1500 | no | 1500; not scrolled |  |  |
| comment box: opened with Ctrl+Alt+M, the selection scrolled away | modules/commentCompose.ts:593 | textarea, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| comment box: Escape with a draft, page scrolled away (Keep editing focused) | modules/commentCompose.ts:366 | button, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| comment box: Keep editing by Escape, page scrolled away | modules/commentCompose.ts:351 | textarea, above | 1200 -> 1200 | no | 1200; not scrolled |  |  |
| thread popover: Escape with a typed reply, page scrolled away | ERROR | page.waitForSelector: Timeout 8000ms exceeded. | | | | | |
| thread popover: Keep editing, page scrolled away | ERROR | page.waitForSelector: Timeout 8000ms exceeded. | | | | | |
| label rename: opened on a label at the window's bottom | modules/labelRename.ts:161 | input, inside | 0 -> 0 | no | 0; not scrolled |  |  |
| contents column: Escape with the focus inside the open overlay | none | | 900 -> 900 | | no focus() call | | |
