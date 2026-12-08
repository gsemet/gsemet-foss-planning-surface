# Add a timeline view of agents and steps to the Batch page

## Goal

On the web board's Batch page, the user sees at a glance who is working in the batch, since when,
and who waits: one lane per agent, one block per step, as wide as it lasted, on a time axis that
ends at "now", with a curve at each start and at each return. The reference is the owner's picture,
`intake/timeline-view.png` (another product; its labels are examples): lanes with a name and a
colour each, the lead first; a labelled block per step; a dashed line while a lane waits; curves
from and back to the lead, with a "3/3" count of the agents that returned.

The design below takes in the design review (`design-review.md`). `prototypes/timeline.html` is its
visual reference (static, invented data). Its top bar and its dark view are not part of the design;
where the prototype and this specification differ, this specification holds.

## Decided by the user (`02-answers.md`)

- timeline-Q1: the view goes **beside the graph** ("À côté du graphe"): a tab or a Graph / Timeline
  switch, and **the graph is kept**.
- Writer's questions, "Tout accepter":
  - Q1, lanes: the steering session, then one per CR Driver, the stack driver and each QA driver; a
    Driver's workers are blocks, not lanes.
  - Q2, lead lane: a line with the start and return points only.
  - Q3, count: one chip per group of agents running together.
  - Q4, time range: the whole batch at a fixed scale, scrolled, opening on "now" (its "pauses at
    their real width" is replaced by D2).
  - Q5, colour: one per agent, with new tokens.
  - Q6, closed batch: a note only.
  - Q7, phone: the tab scrolls sideways; the Graph stays the default.
- Design review, asked by the user: every point it marks "visual/detail" is in this specification.
  - D1, axis labels: "Heures", clock time.
  - D2, a recorded batch pause over 30 minutes: "Repliée", folded into a band.
  - D3, dark theme: "Pas ici", none in this CR.

## What the record holds (read-only facts that bound the view)

All times come from the batch's `events.jsonl`. Nothing new is recorded, no CLI command changes, no
transcript is read.

- A CR's Driver starts at the CR's `take` and returns at its `handback` (result `ready` or
  `blocked`). A later `take` of the same CR starts it again.
- A Driver's steps: `round` (the coder, with its round number) and `phase` (`investigator`,
  `coder`, `inspector`, `review`, `debugger`, `conflict-resolver`, `rebase`, `gate`, `pr`, `ci`,
  `verifier`, `release`; `core/phases.py`).
- A worker's own end is not recorded: a step lasts until the next step of its lane, or the lane's
  return.
- The stack driver and a QA driver start and end at their `agent` events (`cr` = `stack` or `O-k`,
  the agent set, then `null`). They record no step. The end is when the steering session cleared
  the agent, which can be later than the agent's real end.
- A batch pause is a `pause` event, ended by the next `reopen` event.
- The steering session's other events (`take`, `order`, `ask`) are instants with no duration.
- A closed batch's record keeps no events.
- Real steps are very uneven: on one measured batch the median step lasted 2.5 minutes, a third
  lasted under one minute and the longest 47 minutes.

## What changes

Paths under `clients/web/`, `board/` and `core/` are in
`skills/chantier/scripts/cli/src/chantier/`.

### 1. The tab (`clients/web/js/core/router.js`, `js/views/batch.js`)

- A fifth Batch tab, **Timeline**, right after Graph: `TABS` becomes `kanban`, `graph`,
  `timeline`, `gantt`, `cards`. Kanban stays first and the desktop default; Graph stays the phone
  default (`defaultTab` in `js/core/store.js`). The comments that list or count the tabs
  (`store.js`, `batch.js`) name the new one.
- `&t=timeline` opens it, and it is kept on the device like the other tabs. Left and right arrow
  keys on the tab bar move through it as through the others.
- Its module is `js/views/batch-timeline.js`, imported when the tab is first opened (`LOADERS`),
  with `render`, `mount` and `after` like the Gantt. Its sheet `css/views/batch-timeline.css` is
  linked in `index.html` beside the other Batch sheets.
- The Graph, Kanban, Gantt and Time cards tabs, the four figures, the PR column and the title row
  do not change.
- On a phone (760px or less) the five tabs stay on one line: the tab bar scrolls sideways and the
  open tab is brought into view; the page does not scroll sideways (`css/views/batch.css`).
- Every new string goes through i18n, in `js/i18n/en-batch.js` and `fr-batch.js`
  (`batch.tab_timeline`: "Timeline" / "Chronologie"; the lane names, the full and short step
  names, the wait, pause, now, count, read-out and tooltip texts, and the note of a batch with no
  agent yet).

### 2. The data (`board/times.py`, `board/state.py`)

- A new function in `board/times.py` derives the timeline from the events already read once per
  state; `board/state.py`'s `_batch` puts it in the batch as `timeline`. It cannot come from the
  client's `events`, which hold only the last 40 and drop `phase`, `agent` and `reopen`.
- Per lane: its unit (`steering`, a CR id, `stack` or `O-k`), its runs (start; return time, or
  `null` while running; a CR's return result), per run its steps (kind, round number when it has
  one, start, end or `null`), and, for a CR, when it ended (`core/cr_times.ended`: merged,
  cancelled, abandoned), else `null`.
- A run also ends when its CR ends with no hand-back, so no lane of an ended CR stays open.
- The batch's pauses: each `pause` event's time and the next `reopen`'s, or `null` while the batch
  is still paused.
- The detail of a `gate` or `review` phase is carried for the block's tooltip. No agent id, session
  id or path is sent.
- No new op or topic: the field travels with the project state, so it is live as the other tabs are
  and needs no new key right (both board keys already read the state).

### 3. The lanes (`js/views/batch-timeline.js`, `css/views/batch-timeline.css`)

- **Order.** The lead lane first: the batch's steering session, named "Foreman", or "Chief of
  Staff" in direct mode. Then one lane per agent it started, in the order of first start: each CR
  Driver, the stack driver, each QA driver. A Driver's workers are its blocks, not lanes. A lane
  stays for the whole batch once started; a CR never taken has no lane.
- **Head.** There is no left column of names. A lane's name is a head line above its track, placed
  at the lane's first start and held at the view's left edge while the view is scrolled
  (`position: sticky`); desktop and phone share this layout. It holds a small square in the lane's
  colour and:
  - for a CR: the CR chip, the title on one line (cut with an ellipsis, whole in `title`) and its
    state badge, the Graph's (`badge` in `js/views/batch-graph.js`);
  - for the stack driver and a QA driver: its name, and the QA unit (`O-k`);
  - for the lead: "Foreman" or "Chief of Staff".
- **Heights.** A lane is 62px (head 20px, track 26px), the lead's 52px, with a hairline
  (`--line2`) between lanes.
- **Lead lane.** A line only, with no step block: solid while a group of agents is running, dotted
  between two groups. A start is a hollow point on it, a return a filled point in the returning
  lane's colour.

### 4. Axis, scale and pauses

- **Scale.** Fixed, 12px per minute, from the batch's first start to the server's instant
  (`state.now`), with the "now" line in `--accent` at the right end and 44px of room after it, so
  the line and its points are not cut. Blocks and waits keep their real width.
- **Labels.** Clock time in local time: a tick on each round quarter hour, the hours stronger,
  each with a grid line. The day is added on the first label and whenever it changes, after a fold
  included (`8 Dec · 08:00`). A pill above the "now" line says `now 10:24`; a tick label that
  would run into it is not written. The axis shows no time counted back from now.
- **Pauses.** A recorded pause is a hatched band across the lanes (existing `--spend-hatch` and
  `--spend-hatch-bg`) saying `paused 13 h 08` and its two clock times, the words held at the left
  edge while the band is scrolled. Longer than 30 minutes, it is folded to a fixed 150px band with
  no tick inside; 30 minutes or less, it keeps its real width, and words that do not fit are left
  to its `title`. A pause still open runs to "now" under the same rule. A stretch with no recorded
  pause is never folded, even when nobody runs.
- **Scrolling.** Horizontal scroll inside the view's own box (`data-scroll="timeline"`, kept across
  redraws by `js/core/paint.js`); the page never scrolls sideways. Each time the tab's box is drawn
  anew it shows the right end, at "now"; a live redraw keeps the place and moves nothing.
- **Way back.** While the "now" line is out of view, a `now →` chip (the shared chip, as a button)
  at the view's top right scrolls back to it. It is not a zoom or a range control.

### 5. Blocks and waits

- **Blocks.** One per step, 2px apart, with no border: a fill in the lane's tint, the text in the
  lane's colour. The time from a start to the first step is a block too (`Driver`).
- **Labels.** A block shows the longest form of its name that fits: full, else short, else nothing.
  The short forms are i18n keys like the full ones. In English: Driver `Drv`, Investigator `Inv`,
  Coder rN `rN`, Inspector `Insp`, Review `Rev`, Debugger `Dbg`, Conflict resolver `Confl`, Rebase
  `Reb`, Gate `Gate`, PR `PR`, CI `CI`, Verifier `Verif`, Release `Rel`.
- **Very short steps.** A closed step under 14px is not drawn at its own width: alone, it is an 8px
  block with no text; several in a row are one 16px block showing their count (`2`), or their real
  width when that is more. These are the only blocks that may be wider than their time, by at most
  16px, taken from a neighbour; every other block keeps its true start and width.
- **Stack and QA runs.** They have no step: the run is one block, labelled with its duration
  (`7 min`), not with the lane's name again. Its tooltip says that the end is when the steering
  session cleared the agent, which can be later than the agent's own end.
- **Running block.** The open block touches the "now" line with square right corners and carries a
  point on the line (a slow pulse, none under `prefers-reduced-motion`). Its label adds the time run
  so far when it fits (`Coder r1 · 47 min`).
- **Return and wait.** At a CR's return the lane shows the result as the existing state badge
  (`ready`, `blocked`), not restyled, then a dashed line in the lane's colour. The line runs to the
  lane's next start; with none, to the CR's end, where the badge of how it ended stands (`merged`,
  or cancelled or abandoned); with neither, to the "now" line, so a blocked lane reads as waiting
  up to now.
- **Wait words.** A wait wide enough says its duration on the line: `waited 36 min` when it is
  over, `waiting 43 min` when it runs to now. The duration is the real elapsed time, a folded pause
  included. When the gap is too narrow for the result badge, the badge is dropped and the line's
  tooltip keeps the result.
- **Stack and QA waits.** No result: dashed between two runs, nothing after the last.

### 6. Curves and the count

- One curve from the lead's line to the lane at each start, one back at each return. A running
  agent has no return curve.
- Curves are 1.5px, in the lane's colour at half strength, drawn behind the blocks. Hover or focus
  on a lane lights its curves at full strength and dims the others; they stay behind the blocks, so
  no label is covered.
- Agents are grouped as in the picture: a group opens when one starts while none is running, and
  closes when none is left running. The count is of runs: a start of the same lane after a return
  counts as one more.
- A closed group's chip says `n/n`, on the lead's line right after the group's last return. The
  open group's chip says `returned/started`, on the lead's line just before "now".
- The chip is the shared grey chip (`tag` in `js/ui/parts.js`), with no new variant. Its tooltip
  says it in words ("5 of the 10 runs started since 08:02 have returned").

### 7. Reading, keyboard and screen readers

- **Read-out.** One line under the view shows the block pointed at, focused or tapped: the lane,
  the step, its start and end in local time and its duration (`CR-144 · Inspector · 10:16 → now ·
  8 min`); a block that counts several short steps lists each with its time. It is announced
  politely (`aria-live`). Each block also has this text as its `title` and accessible name.
- **Opening a CR.** A click, a tap or Enter on a CR's lane head opens the CR's folder (`opener` in
  `js/ui/open.js`, `crKey` in `js/model/targets.js`). On a block they show the read-out, so that a
  phone can read it.
- **Keyboard.** The view is one tab stop; the arrow keys move between its blocks and lane heads.
  Blocks, heads and the `now →` chip show the accent focus ring.
- **Markup.** The lanes are HTML (a button per block, a link for a CR's head) over one SVG, hidden
  from screen readers, for the grid, the lead's line and the curves.

### 8. Colour (`css/tokens.css`)

- The lead takes `--accent`. The other lanes cycle through six new pairs, in lane order: an ink
  (block text, curve, dashed line, square) and a tint (block fill).

  | Pair | `--lane-N` | `--lane-N-tint` |
  | ---- | ---------- | --------------- |
  | 1    | `#2f5bb5`  | `#e6ecf9`       |
  | 2    | `#8a3aa8`  | `#f1e5f5`       |
  | 3    | `#9a4a1c`  | `#f7e9df`       |
  | 4    | `#56680f`  | `#ebefd8`       |
  | 5    | `#a02e78`  | `#f5e3ee`       |
  | 6    | `#17677f`  | `#deecf1`       |

- Each ink keeps a contrast of at least 4.5 on its tint.
- A lane colour is a block's fill and text, a line and a point, never a state: never a state dot,
  icon or badge. A state is told only by the state badge, with its icon and word, and the state
  colours are not used for lanes.
- The colour comes from a class on the lane (with `currentColor`), and a block's place and width
  through `data-vars` (`js/core/dom.js`): no `style` attribute, and no colour in a custom property
  of the view's sheet. Radii, spacing and type sizes are existing tokens. The view's sheet places
  chips and badges and never restyles them.

### 9. Empty and closed batches

- A running batch with CRs but no start yet shows a one-line note. A batch with no CR keeps the
  page's empty state (`batch.no_cr_yet`).
- A closed batch: the tab shows the note the Gantt shows (`batch.times_none`, added for
  `timeline` in `batch.js`'s `recorded`), and nothing is imported.

### 10. Rules and docs

- `clients/web/DESIGN.md`: read first; a new section "The Batch page's Timeline" states the rules
  of parts 3 to 9; "The Batch page on a phone" gains the tab bar that scrolls sideways; the token
  table gains the twelve `--lane-*` tokens, with their use. No side accent border anywhere.
- `docs/web-board.md`: the Batch section says five tabs, adds `&t=timeline` and a **Timeline**
  paragraph, including that a step's end is the next step's start, that a pause over 30 minutes is
  folded and that a closed batch has no timeline.
- `scripts/docs_screenshots.py` and `docs/demo/`: a Timeline screenshot
  (`docs/web-board/batch-timeline-pc.png`); the demo batch gets whatever events it lacks to show
  lanes.

## Out of scope

- Replacing or changing the Graph, Gantt, Kanban or Time cards. Whether the Gantt and the Timeline
  should both stay is for after the Timeline has been used.
- A dark theme, for this page or the board.
- Recording anything new (worker start and end, idle time, tool calls) or reading host transcripts.
- Step blocks or marks on the lead lane, marks for asks included.
- Colour by state; hiding or shrinking the lanes of ended CRs.
- Folding anything but a recorded pause.
- Cost or tokens per block.
- Spec-writer, spec-critic, Griller, retro-critic and demo-explorer sessions: the batch's events do
  not time them.
- A timeline of a closed batch, or of several projects.
- The CR board pane (`hooks/register.tsx`), `chantier live` and `STATUS.json`.
- Zoom and time-range controls.

## Evidence

- `skills/chantier/scripts/cli/tests/test_board_times.py`, few and parametrized, on prepared
  events: a Driver's start, steps and return; a step ended by the next one; an open run and step
  (`null`); a second `take` after a `blocked` hand-back; a CR cancelled with no hand-back; a stack
  run opened and closed by `agent` events; a pause ended by `reopen` and one still open; no event,
  no run.
- A test on the shipped files, read at the head under test (`router.js`, `batch.js`, `index.html`,
  both `*-batch.js` language files, `tokens.css`): `timeline` is a tab after `graph`; the Graph tab
  is still there and still the phone default; every new key, full and short step names included, is
  in both languages; the view's sheet is linked; each lane ink has a contrast of at least 4.5 on its
  tint.
- `test_board_design.py` and the other board design tests (same folder) pass with the new tokens
  and sheet.
- `just check`, `just eval-dry-run` (the CLI's `src/` changes), the pipeline's
  `just scenario (ubuntu-latest)` and, before ready to merge, the local `scenario` gate, as
  `AGENTS.md` says.
- Checked in a browser at the pushed head, on prepared batch data with very short steps, a blocked
  wait and a pause over 30 minutes, at desktop width and at 390px: the page does not scroll
  sideways; the lane heads hold at the left edge; each block shows a whole form of its name or
  none; the pause is folded; `now →` appears once scrolled back and returns; a tap or focus fills
  the read-out; the keyboard reaches blocks and heads with one tab stop.
- In the PR, screenshots of the Timeline on the demo batch, desktop and phone width, beside one of
  the Graph still there, showing no username or home folder.

## Open questions

None.
