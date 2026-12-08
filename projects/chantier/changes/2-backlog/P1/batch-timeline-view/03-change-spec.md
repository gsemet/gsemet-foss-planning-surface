# Add a timeline view of agents and steps to the Batch page

## Goal

On the web board's Batch page, the user sees who is working in the batch and since when, at a
glance: one lane per agent, one block per step, as wide as it lasted, on a time axis that ends at
"now", with a curve at each start and at each return. The reference is the owner's picture,
`intake/timeline-view.png` (another product; its labels are examples):

- a time axis ending at a "now" line, with relative labels (−45s, −30s, −15s);
- one lane per agent, the lead first, each with its own name and colour;
- one labelled block per step, as wide as it lasted; a dashed line while the lane waits;
- a curve from the parent at each start and one back to it at each end, with a "3/3" count of the
  agents that returned.

## Decided by the user (`02-answers.md`)

1. timeline-Q1: the view goes **beside the graph** ("À côté du graphe"): a tab or a Graph /
   Timeline switch, and **the graph is kept**.

Nothing else was asked. Every point below marked **(Qn)** is the writer's recommendation for an
open question at the end of this file, not a decision.

## What the record holds (read-only facts that bound the view)

All times come from the batch's `events.jsonl`. Nothing new is recorded, no CLI command changes, no
transcript is read.

- A CR's Driver starts at the CR's `take` and returns at its `handback`. A later `take` of the same
  CR starts it again.
- A Driver's steps: `round` (the coder, with its round number) and `phase` (`investigator`,
  `coder`, `inspector`, `review`, `debugger`, `conflict-resolver`, `rebase`, `gate`, `pr`, `ci`,
  `verifier`, `release`; `core/phases.py`).
- A worker's own end is not recorded: a step lasts until the next step of its lane, or the lane's
  return.
- The stack driver and a QA driver start and end at their `agent` events (`cr` = `stack` or `O-k`,
  the agent set, then `null`). They record no step. The end is when the steering session cleared
  the agent, which can be later than the agent's real end.
- The steering session's events (`take`, `order`, `ask`) are instants with no duration.
- A closed batch's record keeps no events.

## What changes

### 1. The tab (`clients/web/js/core/router.js`, `js/views/batch.js`)

- A fifth Batch tab, **Timeline**, right after Graph: `TABS` becomes `kanban`, `graph`,
  `timeline`, `gantt`, `cards`. Kanban stays first and the desktop default; Graph stays the phone
  default (`defaultTab` in `js/core/store.js`; its comment and `batch.js`'s head comment name the
  new tab).
- `&t=timeline` opens it, and it is kept on the device like the other tabs. Left and right arrow
  keys move through it as through the others.
- Its module is `js/views/batch-timeline.js`, imported when the tab is first opened (`LOADERS`),
  with `render`, `mount` and `after` like the Gantt.
- The Graph, Kanban, Gantt and Time cards tabs, the four figures, the PR column and the title row
  do not change.
- New strings go through i18n, in `js/i18n/en-batch.js` and `fr-batch.js` (`batch.tab_timeline`:
  "Timeline" / "Chronologie"; the lane names, step labels, tooltips, the count's label and the note
  of a batch with no agent yet).

### 2. The data (`board/times.py`, `board/state.py`)

- A new function in `board/times.py` derives the lanes from the events already read once per
  state; `board/state.py`'s `_batch` puts it in the batch as `timeline`. It cannot come from the
  client's `events`, which hold only the last 40 and drop `phase` and `agent`.
- Per lane: its unit (`steering`, a CR id, `stack` or `O-k`), its runs (start, return time or
  `null` while running, the return's result for a CR: ready, blocked, merged), and per run its
  steps (kind, round number when it has one, start, end or `null`).
- A run also ends when the CR ends (merged, cancelled, abandoned; `core/cr_times.ended`) with no
  hand-back, so no lane of an ended CR stays open.
- The detail of a `gate` or `review` phase is carried for the block's tooltip. No agent id, session
  id or path is sent.
- No new op or topic: the field travels with the project state, so it is live as the other tabs are
  and needs no new key right (both board keys already read the state).

### 3. The view (`js/views/batch-timeline.js`, `css/views/batch-timeline.css`)

- **Lanes (Q1).** The lead lane first: the batch's steering session, named "Foreman", or "Chief of
  Staff" in direct mode. Then one lane per agent it started, in the order of first start: each CR
  Driver (CR number and title, on one line, cut with an ellipsis, whole in `title`), the stack
  driver, each QA driver. A Driver's workers are its blocks, not lanes. A lane stays for the whole
  batch once started; a CR never taken has no lane.
- **Lead lane (Q2).** A line only, with no step block: the points where the starts leave and the
  returns arrive.
- **Blocks.** One per step, as wide as it lasted, labelled with the step's name (`Coder r2`,
  `Inspector`, `CI`...), cut with an ellipsis when narrow and never narrower than a visible
  minimum. The time from a start to the first step is a block too (`Driver`); a stack or QA run is
  one block. Hover or focus gives the step, its start and end in local time and its duration. The
  open block runs to the "now" line.
- **Waiting.** A dashed line in the lane's colour from a return to the next start, or to the join
  back on the lead lane. After a lane's last return the dashed line stops at the join.
- **Curves.** One from the lead lane to the lane at each start, one back at each return. A running
  agent has no return curve.
- **Count (Q3).** Agents are grouped as in the picture: a group opens when an agent starts while
  none is running, and closes when none is left running. At a closed group's last return a chip
  says `n/n`; while a group is open the chip at "now" says `returned/started`. A start of the same
  lane after a return counts as one more start.
- **Axis (Q4).** From the batch's first start to the server's instant (`state.now`), the "now"
  line at the right edge, labels counted back from now (`−15 min`, `−2 h`). One fixed scale,
  horizontal scroll inside the view's own box (`data-scroll="timeline"`, kept across redraws by
  `js/core/paint.js`); on first opening it shows the right end, near "now". The lane names stay
  readable while scrolled. The page itself never scrolls sideways.
- **Colour (Q5).** Each lane has its own colour, the lead's the accent; the others cycle through a
  small set of new `--lane-*` tokens in `css/tokens.css`.
- A click or Enter on a CR's lane name or block opens the CR's folder (`ui/open.js`, `crKey`), as
  on the Gantt.
- A running batch with CRs but no start yet shows a one-line note. A batch with no CR keeps the
  page's empty state (`batch.no_cr_yet`).
- **Closed batch (Q6).** The tab shows the note the Gantt shows (`batch.times_none`), and nothing
  is imported.
- **Phone (Q7).** The same tab, scrolled sideways inside its box; no layout of its own.

### 4. Rules and docs

- `clients/web/DESIGN.md`: read first; a new section "The Batch page's Timeline" states the rules
  above; the tab order in "The Batch page on a phone" stays true; the token table gains the new
  tokens; the lead lane, curves and chip use no side accent border; the chip is the one chip
  component (`js/ui/parts.js`), not restyled by the view.
- `docs/web-board.md`: the Batch section says five tabs, adds `&t=timeline` and a **Timeline**
  paragraph, including that a step's end is the next step's start and that a closed batch has none.
- `scripts/docs_screenshots.py` and `docs/demo/`: a Timeline screenshot
  (`docs/web-board/batch-timeline-pc.png`) if the demo batch's events give it lanes; add the
  events it lacks to the demo.

## Out of scope

- Replacing or changing the Graph, Gantt, Kanban or Time cards.
- Recording anything new (worker start and end, idle time, tool calls) or reading host transcripts.
- Cost or tokens per block.
- Spec-writer, spec-critic, Griller, retro-critic and demo-explorer sessions: the batch's events do
  not time them.
- A timeline of a closed batch, or of several projects.
- The CR board pane (`hooks/register.tsx`), `chantier live` and `STATUS.json`.
- Zoom and time-range controls.

## Evidence

- `tests/test_board_times.py`, few and parametrized, on prepared events: a Driver's start, steps and
  return; a step ended by the next one; an open run and step (`null`); a second `take` after a
  `blocked` hand-back; a CR cancelled with no hand-back; a stack run opened and closed by `agent`
  events; no event, no lane.
- A test on the shipped files, read at the head under test (`router.js`, `batch.js`, both
  `*-batch.js` language files): `timeline` is a tab after `graph`, the Graph tab is still there and
  still the phone default, every new key is in both languages.
- `tests/test_board_design.py` passes with the new tokens and sheet.
- `just check`, `just eval-dry-run` (the CLI's `src/` changes), the pipeline's
  `just scenario (ubuntu-latest)` and, before ready to merge, the local `scenario` gate, as
  `AGENTS.md` says.
- In the PR, screenshots of the Timeline on the demo batch, desktop and phone width, beside one of
  the Graph still there, showing no username or home folder.

## Open questions

The recommendation is what the text above describes.

- **Q1. Which lanes?** Recommended: the steering session, then one lane per CR Driver, stack driver
  and QA driver, a Driver's workers shown as its blocks. Other: one lane per worker (coder,
  inspector, verifier...), closer to "one lane per agent" but many more lanes, with ends guessed
  from the next step.
- **Q2. What does the lead lane show?** The picture's lead has blocks ("Plan", "Write the draft"),
  but the record holds no duration for the steering session. Recommended: a line with the start and
  return points only. Other: small marks for its orders and asks to the user.
- **Q3. What does the "n/n" count?** Recommended: per group of agents running together. Other: one
  total for the batch (returned / started), at "now".
- **Q4. Which time range?** Recommended: the whole batch at one fixed scale, scrolled, opening on
  "now", with long pauses left at their real width. Other: only the last hour or so; or the whole
  batch squeezed to the window as the Gantt is (short steps become unreadable).
- **Q5. Colour per agent or per state?** Recommended: per agent, as in the picture, with new colour
  tokens (the board's state colours would read as "blocked" or "ready").
- **Q6. A closed batch?** Recommended: a note only, as the Gantt. Other: keep the timeline in the
  batch's record at close (a larger change: the record's content).
- **Q7. Phone?** Recommended: the tab is there and scrolls sideways; the Graph stays the default.
