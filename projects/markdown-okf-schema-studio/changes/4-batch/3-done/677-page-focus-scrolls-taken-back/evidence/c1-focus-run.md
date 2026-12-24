# CR-677, C1: which `focus()` call moves the page, on the untouched base

- commit: `2ad92058611a341eb5c810e127b5763cb5f01bc6` (`src/` untouched)
- Chromium: 160.0.8195.19, headless, `--disable-smooth-scrolling`, window 800x600
- script: `evidence/focus-run.cjs`; every scenario and value: `evidence/c1-focus-run-raw.md`
- list: `grep -rnE "\.focus(\?\.)?\(" src/page`, the calls without `preventScroll: true` (the others are
  out of scope and are not triggered)

"Moves": `window.scrollY` differs just before and just after the call. "Taken back": with a 36 px or
taller height change laid out in the same frame, the page rests elsewhere than after the same action
with that change already settled, and no scroll is reported.

| call (at head of base) | action and state | scrollY before -> after | moves | taken back |
|---|---|---|---|---|
| `checkboxes.ts:254` | radio group taller than the window, ArrowDown / ArrowUp / End / Home with the target out of the window | 1600->55, 100->509, 100->761, 1800->30 | yes | yes (ArrowDown rests 1564, settled 55) |
| `frontmatterListEditor.ts:126` (move) | ArrowDown on a handle scrolled away | 1500->379 | yes | yes (rests 1154, settled 32) |
| `frontmatterListEditor.ts:126` (move) | ArrowUp on a handle: the editor closes (the handle's row is removed to be moved, its `focusout` saves an unchanged list) and the call targets a detached input | 300->300 | no: state not reachable on base | n/a |
| `frontmatterListEditor.ts:175` (drop) | drag from a row, wheel up while dragging, drop on the row at the window's bottom | 638->664 | yes | yes (rests 638, settled 664) |
| `frontmatterListEditor.ts:191` (neighbour) | Backspace on an empty item scrolled away; Enter on an empty last item scrolled away | 1500->485, 100->1552 | yes | yes (rests 1154, settled 139) |
| `frontmatterListEditor.ts:242` (end of drag) | drag, wheel, release outside the list | 1605->521 | yes | yes (rests 359, settled 174) |
| `frontmatterListEditor.ts:251` (remove) | remove button clicked, the next item below the window | 595->912 | yes | yes (rests 595, settled 912) |
| `frontmatterListEditor.ts:277` (Enter) | Enter in an item scrolled away | 1500->379 | yes | yes (rests 1154, settled 32) |
| `frontmatterListEditor.ts:295` (Add) | Add item button focused, scrolled away, Enter | 300->1623 | yes | yes (rests 300, settled 1623) |
| `frontmatterListEditor.ts:316` (`focus()`) | field opened by a click on its cell partly above the window; by Enter on its cell scrolled away; refused save after scrolling away | 1811->201, 900->201, 1700->201 | yes | yes (rests 1539 / 900 / 1354, settled 0) |
| `frontmatterValueEditor.ts:167`, `:325` | `listEditor.focus()`, not a DOM focus: both paths (refused save, opening) end in `:316` | as `:316` | yes | yes |
| `tabs.ts:71` | ArrowRight / End / Home with the tab bar above the window | 622->40 | yes | yes, **even with no other height change**: the switch's own settling pass undoes it (rests 658 / 622 / 622, nothing reported) |
| `codeCopy.ts:218` | Tab from a block to its Copy button (fixed position, inside the window) | 1020->1020 | no | n/a |
| `codeCopy.ts:221` | Shift+Tab from the button, the block partly out of the window (tall block; short block with 90 px left) | 1020->864, 404->321 | yes | yes (rests 984 / 368, settled 828 / 284) |
| `inlineThread.ts:103` | Reply clicked with an empty field above the window | 532->191 | yes | yes (rests 496, settled 154) |
| `findBar.ts:649` | a block has the focus, Ctrl+F, match far, Escape; the same with the Close button | 1543->41 | yes | yes (rests 1507, settled 41) |
| `findBar.ts:588` | Ctrl+F again from the bar (fixed bar: the field is always in the window) | 1543->1543 | no | n/a |
| `findBar.ts:632` | Ctrl+F on a scrolled page (fixed bar) | 700->700 | no | n/a |
| `findBar.ts:670` | window focus event, bar open, focus on the page (fixed bar) | 1543->1543 | no | n/a |
| `hostDialogs.ts:99` | dialog closed while the element focused before it is above the window: Cancel, Escape, answer, replaced by another dialog | 1500->41 | yes | yes (rests 1464, settled 41) |
| `hostDialogs.ts:132`, `:133` | Shift+Tab / Tab round the dialog's ends (fixed backdrop: always in the window) | 1500->1500 | no | n/a |
| `hostDialogs.ts:152` | confirmation opened (fixed backdrop) | 41->41 | no | n/a |
| `hostDialogs.ts:234` | file picker opened (fixed backdrop) | 1500->1500 | no | n/a |
| `commentCompose.ts:351` | Keep editing by Escape, page scrolled away (fixed box, above the window with its passage) | 1200->1200 | no | n/a |
| `commentCompose.ts:366` | Escape with a draft, page scrolled away (fixed box) | 1200->1200 | no | n/a |
| `commentCompose.ts:593` | Ctrl+Alt+M with the selection scrolled away (fixed box) | 1200->1200 | no | n/a |
| `commentThreads.ts:369` | Escape with a typed reply, page scrolled away (fixed popover) | 1200->1200 | no | n/a |
| `commentThreads.ts:375` | Keep editing by Escape, page scrolled away (fixed popover) | 1200->1200 | no | n/a |
| `labelRename.ts:161` | rename icon clicked on a label (fixed box, even below the window) | 499->499 | no | n/a |
| `tocColumn.ts:183` | 500 px wide window, Escape with the focus on a rail entry (fixed rail) | 900->900 | no | n/a |

No `window.scrollTo`, `scrollBy`, `scroll` or `scrollIntoView` ran during any of these calls: no
`blur`, `focusin` or `focusout` handler scrolled.

## Conclusion

The calls that move the page are exactly those the specification expects to (section 2:
`checkboxes.ts`, `frontmatterListEditor.ts`, `tabs.ts`, `codeCopy.ts` Shift+Tab, `inlineThread.ts`;
section 3: the two closings). No other call moves it.

## Found on the way, outside this change

- ArrowUp on the handle of a list field item closes the field's editor on the base (above).
