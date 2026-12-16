# Batch Kanban: a soft shadow where a column can still scroll

Destination: the running batch, batch-36. Written against `main` at `d0979f60`.

`WEB` below is `skills/chantier/scripts/cli/src/chantier/clients/web`; `TESTS` is
`skills/chantier/scripts/cli/tests`.

## 1. Goal

On the Batch page's Kanban tab each column scrolls its own cards, but nothing says so when a card
happens to end near the column's edge. The user asked for "un petit effet d ombre pour comprendre
quand le scroll est possible": a small shadow that tells, at a glance, that a column holds more
cards above or below.

## 2. Decisions

| Id                       | Decision                                                                                              | From                                         |
| ------------------------ | ----------------------------------------------------------------------------------------------------- | -------------------------------------------- |
| kanban-scroll-shadow-Q1  | A small shadow shows where a Kanban column can still scroll.                                          | the user, 2026-12-16                         |
| kanban-scroll-shadow-Q2a | One shadow at the top edge, one at the bottom edge, each only while content is hidden on that side.   | Chief of Staff's default, the user may flip  |
| kanban-scroll-shadow-Q2b | It holds while a card is dragged and while the zoom changes (see question 1).                         | Chief of Staff's default, the user may flip  |
| kanban-scroll-shadow-Q2c | It never blocks a click.                                                                              | Chief of Staff's default, the user may flip  |
| kanban-scroll-shadow-Q2d | The compact cards and a narrow screen behave the same.                                                | Chief of Staff's default, the user may flip  |
| kanban-scroll-shadow-Q2e | Light theme only: the web client has no dark theme.                                                   | Chief of Staff's default, the user may flip  |
| kanban-scroll-shadow-Q2f | The PR shows a screenshot of a scrolled column.                                                       | Chief of Staff's default, the user may flip  |
| kanban-scroll-shadow-Q3  | It joins batch-36. Where it overlaps the Graph view CR, the second of the two to land rebases.        | the user, 2026-12-16; overlap noted by the CoS |

## 3. What the user sees

For each of the three columns (`1-pending`, `2-actives`, `3-done`), on its own:

| State of the column            | Top shadow | Bottom shadow |
| ------------------------------ | ---------- | ------------- |
| All its cards fit, or it is empty | no      | no            |
| Overflows, scrolled to the top | no         | yes           |
| Overflows, in the middle       | yes        | yes           |
| Overflows, scrolled to the end | yes        | no            |

- The shadow lies at the edge of the part that scrolls: the top one just under the column's title
  and sub-line, the bottom one at the bottom of the cards' area. It is drawn over the cards, so a
  white card at the edge does not hide it, and it spans the cards' area and no more.
- It is soft and small: a vertical fade, not a line or a border.
- It is right at the first drawing and stays right, with no action from the user, when:
  - the column scrolls (wheel, finger, scroll bar, keyboard);
  - a live update adds, removes or resizes cards, the scroll position being kept as today;
  - the window changes size, or the column does with no window change (the PR panel above the view
    opens on a narrow page);
  - the zoom changes (50 to 150 %) or the small cards are switched on or off;
  - the board's background is dragged sideways.
- An end is reached within 1 px, so that a fractional position at a zoom other than 100 % leaves
  no shadow at an end. `WEB/js/ui/pan.js` already uses this tolerance.
- It takes no click, hover, touch or wheel: a card, its folder button and the scroll bar under it
  work as before. It is decoration: a screen reader hears nothing and the Tab order is unchanged.
- It moves nothing: the column's height, its scroll length and its cards' positions are the same
  with and without it.

## 4. What changes, area by area

### 4.1 The look: `WEB/css/components/column.css`

The column's sheet draws the two shadows and their shown and hidden states, since `DESIGN.md` has
a component styled only in its own sheet. Colours and sizes come from tokens. If no token fits, add one
to the shadows of `WEB/css/tokens.css` with its row in `DESIGN.md`'s token table; the two must
agree (`TESTS/test_board_design.py`).

The state is off unless the Batch Kanban sets it, so Triage's columns, built by the same
`WEB/js/ui/column.js`, look as they do today. If the column needs new markup, `column.js`
writes it: it is the only module that writes `column*` classes.

### 4.2 The state: the Kanban tab, `WEB/js/views/batch-kanban.js`

The tab measures each column's scrolling part (`.column-body`) and sets the two states. Facts the
Coder needs:

- A redraw replaces the markup and restores the scroll, then runs the tab's `after`. A state set on
  a column is lost there and must be set again in `after`.
- Scroll events do not bubble: listen in the capture phase on the root, as `pan.js` does.
- A window `resize` listener alone misses the PR panel's opening: observe the columns' size too.
  `WEB/js/core/page-width.js` shows the `ResizeObserver` pattern with its guard. A redraw can
  replace the observed elements.
- What `mount` adds, its cleanup removes: no listener or observer stays after a change of tab or
  page.
- Read the sizes of all columns, then write the states, so that scrolling stays smooth.

A CSS background that scrolls with the content does not do: it is painted under the cards. CSS
scroll-driven animations alone do not do either: not every browser has them.

The measuring code may be a small module of its own in `WEB/js/ui/`. No new dependency. No new
word is shown, so `WEB/js/i18n/` does not change.

### 4.3 The documents

- `WEB/DESIGN.md`, "The Batch views: height, navigation and zoom": next to the rule that each
  Kanban column scrolls its cards, say when each shadow shows, that it takes no pointer event, and
  that Triage's columns do not have it.
- `docs/chantier-web.md`, the paragraph on moving around the Kanban, Timeline and Gantt: one
  sentence for the user, that a shadow at the top or bottom of a column means more cards that way.
- `docs/chantier-web/batch-pc.png` shows the Kanban with an overflowing `2-actives` column: take it
  again with the project's script, so that the page shows what ships.

## 5. Out of scope

- Triage's columns (question 2).
- The Batch page's Graph, Timeline, Gantt and time cards, its PR column, and the Batches page.
- A shadow on the left or right for the board's sideways scroll.
- A closed batch: its Kanban tab shows a note and no columns.
- Any change to how a column scrolls, to its scroll bar, to the drag, the zoom or the small cards.
- A dark theme, and a setting to turn the shadow off.

## 6. Overlaps

Neither is a dependency: the second to land rebases and keeps both intents.

- `batch-graph-view-upcoming-in-progress-pa` (Graph view) draws its own edge fades in its own box.
  The one that lands second reuses the first one's token when the look is the same, rather than
  adding a near copy (question 3).
- CR-643 (Gantt drag) may edit `WEB/js/ui/pan.js`, `pan-drag.js` and `WEB/css/views/batch-views.css`.
  This CR needs no change in these three files.

## 7. Evidence

**Tests** (few and fast, in `TESTS`, reading the shipped files at the head under test, never a copy):

- The rule of section 3's table, run on the shipped code under Node, as `web_batches_probe.mjs`
  does: fits, top, middle, end, and 1 px from each end. Parametrized, skipped with no Node.
- The shipped column sheet gives the shadow `pointer-events: none`.
- The existing tests stay green, `test_board_design.py`, `test_board_pan_web.py` and
  `test_web_triage.py` among them.

**In a real browser**, by the Verifier, on the demo data:

1. `2-actives` at the top, in the middle and at the end; a column whose cards all fit; each as in
   section 3's table.
2. The window made taller until the cards fit, then shorter: the shadow goes, then comes back,
   without a scroll.
3. On a narrow page, the PR panel above the view opened and closed: the shadow follows.
4. Zoom at 50 % and 150 %, and the small cards on and off: right at once, and none left at an end.
5. A live update while a column is in the middle: position kept, both shadows still there.
6. A click on a card's folder button lying under the shadow acts as before; the wheel and the
   scroll bar work over it; the background drag still moves the board.
7. A phone's width (375x812), scrolled by touch.
8. The column's scroll length is equal with the shadow shown and hidden.
9. Triage, with an overflowing column: unchanged.
10. Another tab, then back to the Kanban: still right, and no error in the console.

**Screenshots** in the PR's Deliverables, by `.agents/guidelines/screenshots.guidelines.md`: before
and after, on the demo data, with no username or home folder. One at the script's 1400x860, where
`2-actives` overflows at the top position (bottom shadow), and one with that column scrolled to the
middle (both shadows). `scripts/docs_screenshots.py` does not scroll a column today, so the second
needs a scroll step or a capture by hand.

**Gates**: the PR's `check` jobs and `just scenario (ubuntu-latest)` green at its head, and
`chantier gate <cr> scenario` on Windows at the same head before it is called ready to merge.

## 8. Questions for the Chief of Staff

1. **The "dragged card" of Q2b.** No card can be dragged in the Batch Kanban: its cards are
   read-only, and only the board's background can be dragged. Proposal, written into section 3: read
   it as that background drag. Is that right, or was Triage meant?
2. **Triage.** Its columns are the same component. The request speaks of the Kanban only.
   Proposal, written into sections 4.1 and 5: the Batch Kanban only. Should Triage have the shadow
   too?
3. **The size.** The answers say "small" and give no figure; the Graph view's specification has fades
   about 34 px high. Proposal: the Coder picks a smaller one for these narrower boxes, and the
   user judges it on the screenshots. Or should both look the same?
