## find (Chromium 160.0.8195.19)
| find bar, real Escape | no other change | base | 1543 -> 41 | pre 279..322  | posted after: 1 | bar closed; block has focus: true; match 1791..1813 OUT |
| find bar, real Close button | no other change | base | 1543 -> 41 | pre 279..322  | posted after: 1 | bar closed; block has focus: true; match 1791..1813 OUT |
| find bar, Escape | height change (lost 36 px, 1 settling pending) | base | 1543 -> 1507 | pre -1187..-1144 OUT | not reported [] | bar closed; block has focus: true; match 288..311 in window |
| find bar, Close button | height change (lost 36 px, 1 settling pending) | base | 1543 -> 1507 | pre -1187..-1144 OUT | not reported [] | bar closed; block has focus: true; match 288..311 in window |
| find bar, reader scrolled to 800 then Escape | no other change | base | 800 -> 41 | pre | | bar closed; block has focus: true; match 1791..1813 OUT |
| find bar, real Escape | no other change | head | 1543 -> 1543 | pre -1223..-1180 OUT | posted after: 0 | bar closed; block has focus: true; match 289..311 in window |
| find bar, real Close button | no other change | head | 1543 -> 1543 | pre -1223..-1180 OUT | posted after: 0 | bar closed; block has focus: true; match 289..311 in window |
| find bar, Escape | height change (lost 36 px, 1 settling pending) | head | 1543 -> 1507 | pre -1187..-1144 OUT | not reported [] | bar closed; block has focus: true; match 288..311 in window |
| find bar, Close button | height change (lost 36 px, 1 settling pending) | head | 1543 -> 1507 | pre -1187..-1144 OUT | not reported [] | bar closed; block has focus: true; match 288..311 in window |
| find bar, reader scrolled to 800 then Escape | no other change | head | 800 -> 800 | pre | | bar closed; block has focus: true; match 1032..1054 OUT |
## dialog (Chromium 160.0.8195.19)
| previewConfirm, Cancel | focused block bottom -1137 (out of window) | base | 1500 -> 41 | focus back: true | dialogs left 0 |
| previewConfirm, Escape | focused block bottom -1137 (out of window) | base | 1500 -> 41 | focus back: true | dialogs left 0 |
| previewConfirm, answer Delete | focused block bottom -1137 (out of window) | base | 1500 -> 41 | focus back: true | dialogs left 0 |
| previewConfirm, replaced by another, then Cancel | focused block bottom -1137 (out of window) | base | 1500 -> 41 | focus back: true | dialogs left 0 |
| previewConfirm, Cancel | focused block bottom -1137 (out of window) | head | 1500 -> 1500 | focus back: true | dialogs left 0 |
| previewConfirm, Escape | focused block bottom -1137 (out of window) | head | 1500 -> 1500 | focus back: true | dialogs left 0 |
| previewConfirm, answer Delete | focused block bottom -1137 (out of window) | head | 1500 -> 1500 | focus back: true | dialogs left 0 |
| previewConfirm, replaced by another, then Cancel | focused block bottom -1137 (out of window) | head | 1500 -> 1500 | focus back: true | dialogs left 0 |
## radio (Chromium 160.0.8195.19)
| radio group (40, taller than window), ArrowDown | no other change | base | 575 -> 55 | span.myst-radio 293..307 in window | reported |
| radio group (40, taller than window), End | no other change | base | 575 -> 1013 | span.myst-radio 293..307 in window | reported |
| radio group (40, taller than window), ArrowDown | height change (lost 25 px, 1 settling pending) | base | 575 -> 550 | span.myst-radio -202..-188 OUT | not reported [] |
| radio group (40, taller than window), End | height change (lost 25 px, 1 settling pending) | base | 575 -> 550 | span.myst-radio 730..744 OUT | not reported [] |
| radio, next option already in view, ArrowDown | no other change | base | 425 -> 425 | span.myst-radio 175..189 in window | not reported [] | option 21 on screen 402 -> 402 |
| radio, next option already in view, ArrowDown | height change (lost 25 px, 1 settling pending) | base | 425 -> 400 | span.myst-radio 175..189 in window | not reported [] | option 21 on screen 402 -> 402 |
| radio group (40, taller than window), ArrowDown | no other change | head | 575 -> 55 | span.myst-radio 293..307 in window | reported |
| radio group (40, taller than window), End | no other change | head | 575 -> 1013 | span.myst-radio 293..307 in window | reported |
| radio group (40, taller than window), ArrowDown | height change (lost 25 px, 1 settling pending) | head | 575 -> 55 | span.myst-radio 293..307 in window | reported |
| radio group (40, taller than window), End | height change (lost 25 px, 1 settling pending) | head | 575 -> 987 | span.myst-radio 293..307 in window | reported |
| radio, next option already in view, ArrowDown | no other change | head | 425 -> 425 | span.myst-radio 175..189 in window | not reported [] | option 21 on screen 402 -> 402 |
| radio, next option already in view, ArrowDown | height change (lost 25 px, 1 settling pending) | head | 425 -> 400 | span.myst-radio 175..189 in window | not reported [] | option 21 on screen 402 -> 402 |
## list (Chromium 160.0.8195.19)
| list field (40 items, taller than window), Enter in item 5 | no other change | base | 1500 -> 379 | input.okf-list-editor-input 284..316 in window | reported | items 41 |
| list field (40 items, taller than window), Add item button | no other change | base | 300 -> 1623 | input.okf-list-editor-input 284..317 in window | reported | items 41 |
| list field (40 items, taller than window), Enter in item 5 | height change (lost 311 px, 1 settling pending) | base | 1500 -> 1154 | input.okf-list-editor-input -838..-806 OUT | not reported [] | items 41 |
| list field (40 items, taller than window), Add item button | height change (lost -35 px, 0 settling pending) | base | 300 -> 1623 | input.okf-list-editor-input 284..317 in window | reported | items 41 |
| list field (40 items, taller than window), Enter in item 5 | no other change | head | 1500 -> 379 | input.okf-list-editor-input 284..316 in window | reported | items 41 |
| list field (40 items, taller than window), Add item button | no other change | head | 300 -> 1623 | input.okf-list-editor-input 284..317 in window | reported | items 41 |
| list field (40 items, taller than window), Enter in item 5 | height change (lost 311 px, 1 settling pending) | head | 1500 -> 32 | input.okf-list-editor-input 284..316 in window | reported | items 41 |
| list field (40 items, taller than window), Add item button | height change (lost -35 px, 0 settling pending) | head | 300 -> 1623 | input.okf-list-editor-input 284..317 in window | reported | items 41 |
## tabs (Chromium 160.0.8195.19)
| tab set, ArrowRight with the tab bar above the window | no other change | base | 1132 -> 761 | button.myst-tab 71..106 in window | not reported [] |
| tab set, ArrowRight with the tab bar above the window | height change (lost 0 px, 1 settling pending) | base | 1132 -> 725 | button.myst-tab 70..106 in window | not reported [] |
| tab set, ArrowRight with the tab bar above the window | no other change | head | 1132 -> 549 | button.myst-tab 283..318 in window | reported |
| tab set, ArrowRight with the tab bar above the window | height change (lost 0 px, 1 settling pending) | head | 1132 -> 513 | button.myst-tab 282..318 in window | reported |
## codecopy (Chromium 160.0.8195.19)
| Shift+Tab from the Copy button (focus was on button: true) | no other change | base | 1529 -> 1373 | pre -544..601 partly | reported | block has focus: true |
| Shift+Tab from the Copy button (focus was on button: true) | height change (lost 36 px, 1 settling pending) | base | 1529 -> 1493 | pre -700..445 partly | not reported [] | block has focus: true |
| Shift+Tab from the Copy button (focus was on button: true) | no other change | head | 1529 -> 1373 | pre -544..601 partly | reported | block has focus: true |
| Shift+Tab from the Copy button (focus was on button: true) | height change (lost 36 px, 1 settling pending) | head | 1529 -> 1337 | pre -544..601 partly | reported | block has focus: true |
## reply (Chromium 160.0.8195.19)
| Reply pressed with an empty field | no other change | base | 1041 -> 700 | textarea 284..336 in window | reported |
| Reply pressed with an empty field | height change (lost 37 px, 1 settling pending) | base | 1041 -> 1005 | textarea -57..-5 OUT | not reported [] |
| Reply pressed with an empty field | no other change | head | 1041 -> 700 | textarea 284..336 in window | reported |
| Reply pressed with an empty field | height change (lost 37 px, 1 settling pending) | head | 1041 -> 664 | textarea 284..336 in window | reported |
