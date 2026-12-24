# CR-677: raw results of focus-run.cjs

- commit: 2ad92058611a341eb5c810e127b5763cb5f01bc6 (src/ untouched)
- Chromium: 160.0.8195.19 (headless, --disable-smooth-scrolling, window 800x600)
- script: evidence/focus-run.cjs

| scenario | call | element, place before | scrollY before -> after | moves | rest; reported | with a height change: rest (control) | taken back |
|---|---|---|---|---|---|---|---|
| list: drag, page scrolled up, dropped on the item at the window's bottom (dropItem) | features/frontmatterListEditor.ts:175 | input.okf-list-editor-input, partly | 638 -> 664 | yes | 664; reported | 292 (317); features/frontmatterListEditor.ts:175 638->638, features/frontmatterListEditor.ts:242 638->638; pending 1, lost 346 px above; reported no [] (control yes) | yes |
| list: drag, page scrolled up, dropped on the item at the window's bottom (dropItem) | features/frontmatterListEditor.ts:242 | input.okf-list-editor-input, inside | 664 -> 664 | no | 664; reported |  |  |
| list: drag, page scrolled, released outside the list (dragend) | features/frontmatterListEditor.ts:242 | input.okf-list-editor-input, above | 1605 -> 521 | yes | 521; reported | 359 (174); features/frontmatterListEditor.ts:242 1605->174; pending 1, lost 346 px above; reported no [] (control yes) | yes |
