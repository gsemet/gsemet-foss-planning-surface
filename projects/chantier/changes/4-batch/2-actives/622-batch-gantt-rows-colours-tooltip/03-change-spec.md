# Batch Gantt: two-line rows, agent colours and a tooltip

## Goal

On the Batch page of the web board, the Gantt tab reads denser and in the same colours as the
Timeline. Each CR's left cell becomes a short two-line row (line 1: the CR, its state badge, its
PR; line 2: its title on the full width) instead of today's tall compact card; each CR's bar takes
the colour of that CR's agent, as its lane has on the Timeline; and hovering or tapping a part of a
bar shows a tooltip drawn by the board instead of the browser's native SVG `<title>`.

The owner's request and words are those of the CR `batch-views-navigation-and-gantt`
(`intake/request.md` there); this CR was split from it (views-Q7) and is stacked on it: it lands on
top of that CR's navigation half (the views' height, pan and zoom), which it does not change.
Decisions: `02-answers.md`.

## What changes

All of it is in the web client, `skills/chantier/scripts/cli/src/chantier/clients/web/` (below,
paths are relative to it). The change reads `DESIGN.md` first and keeps it true (`AGENTS.md`). No
server, protocol, record, CLI or card change: the data it needs is already in the snapshot
(`batch.crs`, `batch.timeline.lanes`).

### 1. The rows (views-Q1: rendering 3)

- In `js/views/batch-gantt.js`, the left cell `label(c)` stops being the one card (`card()` of
  `js/ui/card.js`, variant `compact`) and becomes a table-like row of two lines:
  - **line 1**: the CR chip (`<span class="tag cr">`), the state badge (`badge(c)` of
    `js/views/batch-graph.js`) and the PR number (`prNumber(c.pr)` of `js/core/format.js`), a link
    to `safeUrl(c.pr)` as the PR column's card has (`js/views/batch-pr-card.js`); nothing in its
    place when the CR has no PR (or its URL is not safe: then the number shows, not linked);
  - **line 2**: the title (`title(c.title)`) on the row's full width, on one line, cut with an
    ellipsis, its full text in the `title` attribute (DESIGN.md, "One-line titles").
- The batch folder chip (`priority: c.stage` of today's card) is not on the row: the row keeps the
  four elements the request names, CR, state, PR, title.
- The row keeps what the card did: it opens the CR's folder (`opener(crKey(c), 'gantt-')`), keeps
  its `data-id="${c.cr}"` (the bar is drawn on the row's measured middle, `drawn()`), and the hover
  and focus light (`bindLight`, `relight`). A click on the PR link opens the PR, not the folder.
- The rows are much shorter than today's cards. The left column (`.gt`'s
  `grid-template-columns: 240px …`, `220px` at 700 px or less, `css/views/batch-gantt.css`) may
  narrow when the row stays readable. Rows are separated by hairlines (`var(--line)`); no side
  accent border (DESIGN.md "Rules"). Existing tokens only, no new colour, size or token.
- A row is not a card (it is not built by `js/ui/card.js`, DESIGN.md "One card"); its styles live
  in `css/views/batch-gantt.css`.
- The test `test_a_batch_view_draws_the_batch_folder_chip_not_a_priority`
  (`skills/chantier/scripts/cli/tests/test_board_design.py`) takes `gantt` out of its list of views
  that must hold `priority: c.stage` (spec critic finding 8); it still checks that no view uses
  `c.priority`.

### 2. The colours: by agent, as the Timeline (views-Q2)

- A CR's bar takes the colour pair of that CR's lane on the Timeline: with `i` the index in
  `state.data.batch.timeline.lanes` of the lane whose `unit` is the CR's id, the bar is drawn under
  the class `l${(i % COLORS) + 1}` (`COLORS = 6`), read as `currentColor` (`--lane-N` ink,
  `--lane-N-tint` fill), the same rule and the same index as `laneOf` in
  `js/views/batch-timeline-lanes.js` (the six pairs cycle in lane order, the lanes sorted by their
  first start, `board/times.py`). The same CR has the same colour on both tabs. The rule is read
  from one place both views share, not copied (a small exported helper, e.g. in
  `js/model/timeline.js`, that `laneOf` uses too).
- A started CR whose id names no lane in `batch.timeline.lanes` (or a snapshot with no `timeline`)
  has no lane colour: its bar is drawn in the neutral ink (`--ink3`, with `--line` as its tint),
  never a state colour (`02-answers.md`, settled by the Chief of Staff).
- The `--state-*` colour rules of the bars go (`.batch .gt-svg .blocked` to `.merged, .done` in
  `css/views/batch-gantt.css`): the colour says whose bar it is, the row's badge says how it went
  (DESIGN.md "The Batch Timeline": never a state colour on a lane).
- A bar keeps its segments, one per period in a state (`c.times.segments`), told apart without a
  state colour: a thin gap or hairline between two segments. The open segment (`to === null`) stays
  hatched, in the lane's ink, and runs to the "now" line. The hatch patterns in `defs()`, today one
  per state (`hatch-${state}`), become one per lane colour.
- The end mark (the round mark of a finished CR: merged or done green, cancelled or abandoned grey)
  and the "not started" cross keep their state colours (`02-answers.md`): they are markers, not
  bars. Only those two keep a `--state-*` rule in the sheet.
- The dependency arrows (`edges`, `marker()`) and the light are unchanged.
- No new colour or token.

### 3. The tooltip

- Hovering a part of a bar (a segment, the end mark, the cross) shows a tooltip drawn by the board,
  and the SVG `<title>` elements of those parts go (`segment()`, `cross()`). The tooltip says:
  - on a segment: the CR, the state's word (`state.*`), the span (`batch.gantt_span`, "now" for the
    open segment, `batch.gantt_now`) and how long it lasted, formatted by the Timeline's own
    `dur()` (exported by `js/views/batch-timeline-lanes.js`: "under 1 min", "36 min", "1 h 44"),
    not a copy of it;
  - on the end mark: the CR, the end state's word and the end time, with no length (the segments
    carry it; `02-answers.md`, settled by the Chief of Staff);
  - on the cross: the CR and `batch.gantt_not_started`.
- It opens on hover and on a tap (a phone has no hover); a tap elsewhere, or leaving the part,
  closes it. No keyboard focus on bar parts (`02-answers.md`): the SVG stays `aria-hidden`, and the
  row (focusable, with its badge and title) stays the keyboard's reading of a CR.
- It is one element of the board (`role="tooltip"`), styled as the title row's tips (`.tip` in
  `css/views/batch.css`: panel, line, shadow, text tokens), kept within the screen: anchored to the
  part and flipped or clamped to stay inside the Gantt's box and the window, on a phone too
  (DESIGN.md "The Batch page's title row" says how its tips stay on screen). Its place is set
  through custom properties, never a `style` attribute in markup (the CSP, `board/reply.py`:
  `style-src 'self'`; DESIGN.md "The Batch Timeline": `data-vars`).
- A live redraw (`after()`) closes it or keeps it on the same part; it never stays on a part that
  is gone. Its listeners are bound in `mount` and removed by its cleanup.
- The hint under the Gantt says the tooltip opens on hover and on a tap. The Gantt stops using the
  Graph's shared hint `batch.hover` and gets its own key, `batch.gantt_hint`, wherever the
  navigation CR puts the views' hint lines.

### 4. Words, design file

- New keys in `js/i18n/en-batch.js` and `js/i18n/fr-batch.js`, both (DESIGN.md "Words"):
  `batch.gantt_hint`, and any tooltip word the three tooltips need (e.g. a "lasted {d}" line, the
  end mark's line).
- `DESIGN.md`: a section "The Batch Gantt" (or that section's rows, colours and tooltip parts, if
  the navigation CR has written it): the two-line rows and their four elements, no folder chip; the
  bars in the lane's colour pair by the Timeline's index, never a state colour on a bar; the end
  mark and cross in their state colours; the board's tooltip on hover and tap, none on keyboard
  focus. The sheet's header comment in `css/views/batch-gantt.css` and the file comment of
  `js/views/batch-gantt.js` ("in that state's colour", "The label cards") are kept true.

## Decisions of `02-answers.md`, each kept

- views-Q1, rendering 3 (line 1 CR, state badge, PR; line 2 title on the full width): §1.
- views-Q2, colours by agent, as the Timeline: §2.
- views-Q7, split from the navigation CR, stacked on it: Goal; nothing of the navigation half here.
- End mark and cross keep their state colours: §2. The tooltip opens on hover and tap, no keyboard
  focus on bar parts: §3.
- Spec critic finding 8, `gantt` out of the list of
  `test_a_batch_view_draws_the_batch_folder_chip_not_a_priority`: §1.
- A started CR with no lane: neutral ink, never a state colour: §2.
- The end mark's tooltip: the CR, the end state and the end time, no length: §3.
- Destination batch-35; no spec critic for this CR (`02-answers.md`).

## Out of scope

- The views' height, pan, zoom, buttons and keyboard scrolling: the CR
  `batch-views-navigation-and-gantt`, below this one in the stack.
- The Graph, the Timeline (its look, its colours), the Kanban, the time cards and the PR column.
- The arrows of the Gantt and the hover light.
- The Gantt on a closed batch (it shows the `batch.times_none` note, `js/views/batch.js`).
- Any server, protocol, record or CLI change.

## Evidence

- `just check-changed <base>` for the worker, `just check` green at the PR's head (Biome over the
  web client; `tests/test_board_design.py` with the list changed in §1; the existing Gantt checks
  of `tests/test_board_graph_arrows.py`, which still hold: the arrows' `marker-end`, `edges(`, the
  box's `overflow-x: auto`).
- A shipped-files test in `skills/chantier/scripts/cli/tests/` (beside
  `test_board_graph_arrows.py`), reading the files at the head under test:
  - `js/views/batch-gantt.js` no longer calls `card(` and no longer holds `priority: c.stage`; the
    row's markup holds the CR chip, `badge(`, `prNumber(` and the title;
  - the Gantt's segments and cross carry no SVG `<title>`;
  - the bars' colour comes from the lane class (`l1`..`l6`) through the helper `laneOf` uses too;
    `css/views/batch-gantt.css` holds no `--state-*` rule for a segment, only for the end mark and
    the cross;
  - `batch.gantt_hint` and every new `batch.*` key the Gantt uses are in both `en-batch.js` and
    `fr-batch.js`;
  - `DESIGN.md` holds the Gantt section's rules of §4.
- A browser check (Playwright, as `scripts/docs_screenshots.py` drives the demo, clock fixed) at
  laptop 1400x860 and phone 375x812, on the Gantt tab:
  - each row is two lines (line 1 CR, badge, PR; line 2 title), and a row is shorter than today's
    card (its height measured before and after);
  - a CR's bar has the same computed ink as that CR's lane on the Timeline tab; a started CR with
    no lane (a fixture snapshot with it removed from `timeline.lanes`) has the `--ink3` ink;
  - the end mark's tooltip shows the CR, the end state and the end time, and no length;
  - hovering a segment (laptop) and tapping one (phone, touch emulated) shows the board's tooltip
    with the CR, the state and the span, within the window's bounds; a tap elsewhere closes it;
  - a click on a row opens the CR's folder; a click on its PR number does not.
- Screenshots before and after (`.agents/guidelines/screenshots.guidelines.md`,
  `just docs-screenshots-pr <out> <checkout> batch-gantt`), laptop and phone, the tooltip shown on
  one, in the PR's Deliverables.

## Open questions for the Chief of Staff

None: the draft's two questions (a bar with no lane, the end mark's tooltip) are settled in
`02-answers.md` and written in §2 and §3.
