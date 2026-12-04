## Summary

On a phone the web board was hard to use. Three pages (Notifications, PRs, Dashboard) did not scroll to their last item, several pages wasted vertical space, and the view jumped back to the left or top after a refresh or a change (for example when a Triage priority box was collapsed, or when new data arrived on the Batch view).

This change fixes the jump at its root (one place redraws every page), makes the shell follow the visible height of a phone so the last item is reachable above the bottom bar, puts Triage's columns and the last column's two halves in their own scrollers with sticky heads, shows four attention tiles on one row on Home, tightens History's phone layout and adds a Chronological / By state switch there.

## Deliverables

What a phone user gets (375 x 812, the board on its fictional demo; numbers measured before at the base and after at the head):

| Page | Before | After |
|---|---|---|
| Triage, collapse a P1 box | swiped column offset 289 -> 0 (jumps back to the first column) | main 0 = 0, swiped column 289 = 289, column body 120 = 120 (kept) |
| Batch, a data redraw (head `e625836`, base redone: the graph is one vertical column with no sideways scroll, `.gscroll` 349 = 349) | graph scroll 150 -> 0 at the old base | `.main` scroll 120 -> 120 on the graph, kanban and cards tabs (measured at `f365afc`, `7766717` and `e625836` are clean rebases of it); kanban board 575 / 926 / 351 -> unchanged |
| Home | five tiles on three rows | four tiles on one row |
| History, page height | 968 px, no switch | 673 px (chronological), 706 px (by state) |
| Shell | page 100vh, bottom bar fixed over the content (73 px bar, 62 px reserved; toast 1 px and selection bar -3 px from the bar) | page 100dvh, the bar takes its own room and is as tall as its token (73 px); the last item of Notifications, PRs and Dashboard ends above the bar; toast clears it by 12 px, selection bar by 8 px |
| Triage layout | page 1674 px tall, columns do not scroll, heads static | page 739 px (no page scroll), columns scroll in themselves, lane heads sticky, last column in two halves |

Screenshots after the change, 375 x 812, the board on its fictional demo (before at the base `55f9b451` is given by the numbers above; no before screenshots were taken). Each is carried from `314ae01`: the head moved to `7766717` by a conflict-resolved restack, and to `e625836` by a clean rebase, after which the CR's own patch differs in one hunk only (`js/views/home.js`'s `render`, the Project block of CR-544), and the pictures were not retaken. There is no Home screenshot: the old one predates the Project block that now sits under the tiles, and a new one would show the plan path (see Known gaps).

| Triage: sticky heads | Triage: the last column's two halves |
|---|---|
| ![Triage, sticky column and lane heads while a column scrolls (carried from 314ae01)](https://github.com/user-attachments/assets/87185f7f-c906-490a-9bb1-e88d3901ef81) | ![Triage, the last column in two halves, each scrolling (carried from 314ae01)](https://github.com/user-attachments/assets/aabd0b13-951b-4424-b70b-638127e9e20e) |

| Dashboard: the last card above the bar | History: Chronological |
|---|---|
| ![Dashboard scrolled to its end, the last card above the bottom bar (carried from 314ae01)](https://github.com/user-attachments/assets/87c62f2f-ac4f-46d3-93db-240cfd457f0f) | ![History, Chronological view (carried from 314ae01)](https://github.com/user-attachments/assets/3375bdbd-9c2f-438b-8723-9a787bdb7476) |

| History: By state |
|---|
| ![History, By state view (carried from 314ae01)](https://github.com/user-attachments/assets/c31f094f-c434-465f-afca-885cb1aa70ac) |

Choices made:

- A redraw keeps every scroll position in one place (`js/core/paint.js`); no page adds a scroll rule of its own.
- Triage is bounded to the visible height at every width, not only on a phone (the only way its existing last-column rule can work); desktop Triage now scrolls inside its columns.
- The Chronological / By state choice is a device preference, like Triage's fold.

## Blast radius

Grade: 2

The redraw and the shell are shared by every page of the board, and the Triage height rule applies at every width. Revert is a plain `git revert`; the change touches only the web client's files, its design doc and tests.

## Autonomous decisions

- Triage is bounded at every width rather than only on a phone, because a phone-only rule would leave the last-column rule dead on desktop.
- `data-scroll` is kept as a name that wins over the generic capture, so the Gantt, journal and file panel keep working unchanged.
- The Home sub-lines of "to review: none" and "next batch" are shortened (both languages) to fit a 375 px tile; the compact figure card is scoped to Home's tiles, other pages' figure cards keep their size.
- The bottom bar's token `--bar-height` is raised from 62 px to 73 px, the bar's real height, and the bar is sized by it, so the toast and the selection bar (offset by the token) clear it.
- History's groups use the words the page already shows for its state chips ("merged", "PR opened", "dropped"), and the existing "Releases" word.

## Known gaps

- **UNVERIFIED:** the effect of a real phone's dynamic browser toolbar (`100vh` against the visible height). Headless Chromium has no dynamic toolbar; the run proves the shell is `100dvh` and the bar is in the flow, not the toolbar's behaviour.
- On Triage the toast floats over the selection bar when both are showing; it did so before this change and the toast is short-lived.
- The Notifications page overflows its page by 8 px at 375 x 812 on the demo (747 against 739); the last item is above the bar.
- No screenshot from a real phone session; the screenshots are of the fictional demo in a headless phone-size browser, after the change only, and carried from `314ae01` (see Deliverables).
- Home screenshot to retake, hiding the plan path: the Home page now shows CR-544's Project block under the tiles, with the plan's path; no Home image is published or attached until one is taken with that path not shown.
- **UNVERIFIED** on the real demo data: History's "dropped" and "Releases" groups and their order; the demo holds no such event, so they were shown with a labelled synthetic update frame.

<details>
<summary>Details</summary>

## Changes

- `js/core/paint.js`: capture and restore of the scroll of the painted root, the scrollers that contain it (`.main`) and every scrolled element of the markup, found again by `data-scroll`, else `data-key`, else its place.
- `css/shell.css`, `css/tokens.css`: `.app` is `100dvh`; on a phone the bottom bar is in the flow, sized by `--bar-height` (73 px), and `.main` loses its bottom padding; the view that holds Triage is a flex column.
- `js/views/home.js`, `js/i18n/en-write.js`, `js/i18n/fr-write.js`, `css/views/home.css`: the "Written by the board" tile and its words removed; four tiles on one row on a phone with a compact figure card scoped to them.
- `css/views/triage.css`, `css/components/column.css`: Triage fills the bounded view; column heads and lane heads are sticky.
- `js/views/history.js`, `js/views/history-view.js` (new), `css/views/history.css`, `js/i18n/*-history.js`, `js/core/store.js`: the switch, the four groups, the `historyView` device preference, the phone layout.
- `DESIGN.md` of the web client and the tests (`tests/test_board_phone.py` new, `tests/test_board_history_client.py`).

## Impacts

The board is usable on a phone: nothing jumps, every page scrolls to its end, Triage and History take less height. Desktop Triage now scrolls inside its columns. The bottom bar is now 73 px, matching its token. The screenshots show Triage's sticky heads and halves, the Dashboard's end and both History views.

## Test plan

- [x] New or changed tests (they fail on the previous code): eight parametrized checks of `tests/test_board_phone.py`; the first six were run against the base client and fail there, the two bar-height and Home-only checks fail on the first version of this change and cannot hold on the base (its bar has no height)
- [x] Local gates: `just check` at `f365afc` (3310 passed, 39 skipped; second verification's run), at `7766717` carried from `f365afc`: clean rebase, at `e625836` carried from `7766717`: clean rebase; `just eval-dry-run` (26 of 26 cases as expected) carried from `314ae01`: restacks since (the CI job `just eval-dry-run` is SUCCESS at `f365afc` in the verification's record)
- [x] Evidence: before at the base `55f9b451`, after measured at `f365afc` (phone-size run of the demo, numbers above), at `7766717` carried from `f365afc`: clean rebase, at `e625836` carried from `7766717`: clean rebase; screenshots carried from `314ae01` (Home dropped, see Known gaps)
- [x] Review: approved at `314ae01` (carried from `55f9b45`: the reviewed tree was committed unchanged)
- [ ] Verified: re-verification pending at `e625836` (second judgment at `f365afc`: code and tests hold; its description findings are fixed in this text)
- [ ] CI at `e625836`: pending (`gh pr checks 524`: all five jobs pending when read); at `f365afc` the verification's record reads `just check` ubuntu and windows, `just eval-dry-run` and `just scenario` SUCCESS (macos still running then)

## Internal references

CR-545 the-web-board-is-hard-to-use-on-a-phone. Work files: the CR folder's `work/coder/r1.md`, `work/investigator/investigation.md`, `work/scratch/probe6.py`, `work/scratch/after/*.png`.

</details>
