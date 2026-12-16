# Timeline: the project's and the surface's slots over time

## Goal

The batch Timeline shows which agents ran and when, but not how many slots were in use. The user wants to see, above the lead's life line and on the same time scale, how full the batch was at each moment, on two lines:

- **Project slots**: the slots used over the slots the project's batch has.
- **Surface slots**: the workers running in the whole planning surface (all projects) over the surface limit. It turns orange when the surface is full, so the project cannot fill its own slots.

The surface limit does not exist yet: the CR `a-maximum-of-active-workers-per-surface-` (backlog P1) brings it. Until the board knows a limit, the Surface line is not drawn. This CR therefore shows the Project line on every open batch, and makes the page ready to draw the Surface line when the server gives it.

## Behaviour

### The boxes

One box per stretch of time during which the figures do not change, from the stretch's start to its end, with `used/total` in its middle. The design is `intake/mock-slots.html`, version 3. From top to bottom: the axis, "Project slots", "Surface slots" when there is one, the lead's lane, the CR lanes.

| Box | When | Look |
| --- | --- | --- |
| idle | nothing used (`0/4`) | grey fill, hairline border, grey text |
| some free | used, below the total (`3/4`) | accent tint, accent-light border, accent text |
| full | used at or above the total (`4/4`) | solid accent, white text |
| surface limit reached | Surface line only: the surface is at its limit while the project still has free slots | orange tint, border and text, with "full: 4 in other projects" |

- When the surface is at its limit and the project's own slots are all used, the Surface box is the plain "full" one: nothing keeps the project from filling its slots.
- While the Surface box is orange, the Project box of the same moment adds "held back" after its figures and keeps its own colour.
- A legend line under the view names the looks: "none running", "some free", "full", and "surface limit reached" only when the Surface line is drawn.

### What a used slot is

The Project line counts what `rails.held` counts, the figure `take` checks and the page already shows as the batch's slots: each CR in `working`, plus each open QA order. The stack driver holds none. A CR handed back, blocked, held or parked holds none.

| Event | Effect on the Project line |
| --- | --- |
| `take` of a CR | the CR holds a slot; a second `take` of a CR that already holds one (after a `reclaim`) changes nothing |
| `handback` (any result, with or without a PR) | the CR's slot is free |
| `hold`, `park`, `cancel`, or the CR's end | the CR's slot is free, if it held one |
| `order drop` of a working CR | nothing: the slot is free at the `cancel` that follows |
| `order qa` | the order holds a slot until its `order-done` |
| `order slots <n>` | the total becomes `n` at the order itself, not at its `order-done` |

- `order slots` may put the total under what is used: the box reads `3/2`, in the "full" look. `0` is a valid total: `0/0` is idle, `1/0` is full.
- The last stretch is open: it ends at "now" and shows the same figures as the batch's current slots (`slots.taken` and `slots.total`).
- A batch's total is known from its opening. A batch opened before this change whose slots were changed since does not hold its opening number: before its first `order slots`, the box reads `2/?`, with the idle or "some free" look, and its tooltip says the total was not recorded. No number is guessed. The batch that is running, batch-36, is in this case.

### On the canvas

- A box follows the Timeline's scale: zoom, folded pauses, start and "now" included. What falls before the first agent's start is not drawn.
- Each line's label is on its own short row above its boxes, stuck to the left edge while the view scrolls, as the lane heads are. The mock's left gutter does not exist on this canvas, and a label on the boxes would hide the first figures.
- A box is never made wider than its stretch. Its text is the longest that fits: the figures and the words, then the figures alone, then nothing. In a box wider than the window the text stays in view while the view scrolls.
- The box's tooltip gives the line's name, the figures, the words if any, the two clock times and how long it lasted. Hovering or tapping a box says the same on the read-out line above the view.
- The boxes are not in the arrow navigation, which goes on moving between blocks and lane heads only.
- A closed batch keeps no events: its Timeline shows the same note as today.

## What changes

Paths are under `skills/chantier/scripts/cli/src/chantier/`, unless they begin with `docs/` or `tests/` (`tests/` is `skills/chantier/scripts/cli/tests/`).

### Server

- **`commands/opening.py`**: the `open` event also records the opening number of slots, as `slots`. Nothing else in the record changes.
- **`board/times.py`**: `timeline` also returns `slots`, computed from the events by the rules above:

  ```json
  "slots": {
    "project": [{"from": "<iso>", "to": "<iso or null>", "used": 2, "total": 4, "held_back": false}],
    "surface": null
  }
  ```

  `total` is null when it is not known. Neighbouring stretches with the same values are one stretch, and a stretch of no duration is dropped. The opening total is, in this order: the `open` event's `slots`; with none and no `order slots`, the batch's current slots; else null. The module's rule "nothing but times, kinds and a step's detail leaves here" is updated to name these counts.
- **The Surface line's data**: `surface` is null in this CR. When it is not null, it is a list of `{from, to, used, total, others, capped}`: `others` is the workers of the other projects, `capped` is true when the surface is at its limit while the project has free slots. `held_back` is true on the project's stretches for the same moments, the stretches being cut there. The server decides both flags; the page only draws them. Computing them belongs to the surface-limit CR.
- **`board/state.py`**: `_batch` passes the batch's current slots to `timeline`. The existing `slots` field (`taken`, `total`) is unchanged.

### Web client (`clients/web/`)

Read `DESIGN.md` there first and keep it true.

- **A new module, `js/views/batch-timeline-slots.js`**: the slot lines and the legend, from `timeline.slots` and the scale. Positions and widths go through `data-vars`, never a `style` attribute (the CSP forbids it). A `project` list that is missing (an older server) draws no line.
- **`js/views/batch-timeline.js`, `js/views/batch-timeline-lanes.js`**: the lead's line, the curves, their points, the lanes and the canvas height (`RAIL_Y`, `yc`, `height`) move down by the height of the lines really drawn: none, one or two. The axis stays at the top, and the pause bands and the "now" line cross the slot lines too.
- **A new sheet, `css/views/batch-timeline-slots.css`**, linked in `index.html`. Colours come from `css/tokens.css` only. The orange uses `--warn-ink` for the text and `--state-waits` for the border; the tint (`#fbf1de` in the mock) becomes a token if none has that value. The idle text uses a grey that reads at 4.5:1 on its fill, which the mock's does not.
- **`js/i18n/en-batch.js`, `js/i18n/fr-batch.js`**: the new `batch.tl_*` words in both languages. English: "Project slots", "Surface slots", "held back", "full: {n} in other projects", and the four legend words. French: "Slots du projet", "Slots de la surface", "retenu", "plein : {n} dans d'autres projets", "aucun en cours", "il en reste", "plein", "limite de la surface atteinte".
- **`DESIGN.md`, "The Batch Timeline"**: the slot lines, their four looks, their place and the null Surface line. It says, as does the header of `batch-timeline.css`, that the rule "never a state colour" is about the lanes: the orange of the Surface box is the one exception on this canvas. The token table follows if a token is added.

### Docs

- **`docs/web-board.md`**, the **Timeline** paragraph: the Project line and how to read its boxes. The Surface line is not described as available; the surface-limit CR documents it.
- **`docs/web-board/batch-timeline-pc.png`**: taken again with the `batch-timeline` view of `scripts/docs_screenshots.py`.

## Decisions

- **Q1, two lines**: one for the project's slots used over the project's slots, one for the surface's workers over the surface limit.
- **Q2, the labels**: "Project slots" and "Surface slots".
- **Q3, the design**: boxes, one per stretch of time, as in `intake/mock-slots.html` version 3.
- **The Chief of Staff's assumption, not asked to the user**: with no known surface limit the Surface line is not drawn; the Project line is drawn from the batch's slots and their changes by `order slots`.
- **Destination**: the running batch, batch-36.

## Out of scope

- The surface limit itself: its key, its count of workers, its effect on `take`, its history, and the server's `surface` data. They belong to `a-maximum-of-active-workers-per-surface-`.
- Writing the opening slots into a batch already open.
- The Gantt, the Graph, the Kanban and the time cards.
- `chantier live`, `status` and the STATUS files.
- A Timeline for closed batches.
- Changing the slots from the board: it edits no batch.

## Evidence

1. **The series**, parametrized cases in `tests/test_board_times.py`, each checking the whole `project` list:
   - takes and hand-backs, with the open last stretch;
   - a reclaim and a second take of the same CR: no change of figure;
   - a hold, a park and a cancel of a working CR, and a hold of a ready CR (no change);
   - an `order drop` of a working CR, freed only at its `cancel`;
   - a QA order up to its `order-done`;
   - `order slots` down to under what is used, down to 0, and its effect at the order and not at its `order-done`;
   - the opening total: from the `open` event; from the current slots with no `order slots`; null before the first `order slots` of an older batch.

   `surface` is null in all of them. The existing cases of this file still hold for `lanes` and `pauses`.
2. **The same rule as the record**: one test drives a batch through the CLI in-process (open, two takes, a hand-back, `order slots`) and checks that the `open` event holds the slots, and that the last stretch's `used` and `total` equal the board's `slots.taken` and `slots.total`.
3. **The page**: a test renders the shipped module under Node, in the way of `tests/web_cost_shares_render.mjs`, and checks:
   - with `surface` null: one line, no orange box, no "held back", three legend entries;
   - with prepared Surface data: two lines, an orange box with "full: 4 in other projects", "held back" on the project's box, a plain "full" Surface box when the project is full too, four legend entries. The text is prepared because no server gives this data yet; the module under test is the shipped one;
   - `3/2` is full, `0/4` is idle, a null total reads `2/?`;
   - a box too narrow for its text has none, and keeps its tooltip;
   - the same labels in French.
4. **The shipped files**, in `tests/test_board_timeline_web.py`: the words test also reads the new module, the new sheet is linked, and each look's text reads at 4.5:1 on its fill. `tests/test_board_design.py` stays green.
5. **Geometry**, in a browser on the demo: the lead's line, the curves and their points meet the blocks with no line, one line and two lines drawn, at the widest and narrowest zoom, over a folded pause, and while scrolling. `scripts/web_narrow_audit.py` finds no new defect on the Timeline against the base.
6. **Screenshots**, by `.agents/guidelines/screenshots.guidelines.md` (demo data, fixed clock, no username or home folder): the Timeline before and after, wide and phone, on `docs/demo/`; and one picture with both lines, from a temporary copy of the data that is not committed, its caption saying the Surface data is prepared.
7. **The project's gates**: the PR's `check` jobs; the long gate `just scenario (ubuntu-latest)` green at the PR's head, since this changes the CLI's package; and the local Windows `scenario` gate before the PR is called ready, owed by this CR only if it is on top of its part of the stack.

## Questions for the Chief of Staff

1. **Where is the Surface line built?** This specification draws it here, tested on prepared data, and leaves its data to the surface-limit CR; until then the code is shipped but never seen by the user. The other way is to move the whole Surface line to that CR and ship only the Project line here. Recommended: as specified, since the user has approved both lines as one design.
2. **When is the surface "holding back" the project?** The mock turns orange as soon as the surface is full while the project has free slots. With no CR ready to start, the project is not held back by the surface, and the words would be untrue. Should the orange also need a CR waiting for a slot? Nothing changes in this CR: the answer is for the surface-limit CR, which computes the flag.
3. **Is `2/?` right for batch-36?** Its opening total (4) is only in the prose of its `brief.md`, not in the record, so the line reads `2/?` until the `order slots` of 2026-12-15 16:59 UTC. Only batches already open with a slots order are concerned.
