# Design review: the Batch page's Timeline tab

Review of `03-change-spec.md` as it stood on 2026-12-08, against the owner's picture, the answers
in `02-answers.md` (settled), the board's `DESIGN.md` and the Gantt tab. The improved design is
drawn in `prototypes/timeline.html` (static, example data invented, light and a dark sketch, phone
width too). Its bar at the top is the prototype's own and switches the two points that need the
user (D1, D2) between the proposal and the spec.

Each point is marked **visual/detail** (can go straight into the spec) or **decision** (changes a
user decision or the scope: to ask, with a recommendation). No point needs data the record does not
hold; where a point adds a field to `timeline`, it says which event it comes from.

## What the record's real shape says

Measured on one running batch's `events.jsonl` (seven CR lanes, 63 steps, 4 h 30 from first start
to now), with the spec's own rule that a step ends at the next one:

- the median step lasts 2.5 minutes; 22 of 63 last under one minute, 34 under three;
- `pr`, `gate`, `ci` and `verifier` are often recorded within the same minute, so several steps
  have no width at all;
- the longest step lasts 47 minutes; one lane waited 1 h 44 between a blocked hand-back and its
  next take;
- an ask to the user follows a hand-back within a minute.

The picture shows four lanes, steps of similar length, starts at the same instant. A batch is not
that: starts are staggered, most steps are very short beside a few long ones, and lanes wait for
the user. The weaknesses below come from that gap.

## Weak points and improvements

### 1. Half of the blocks cannot hold their label, and a minimum width bends time (visual/detail)

The spec asks for a label on every block and a visible minimum width. With a third of the steps
under a minute, a minimum width either overlaps the next block or pushes every later block off its
true time, on a view whose one promise is "as wide as it lasted".

Proposed:

- **Scale: 12 px per minute**, fixed. A desktop width shows about 75 minutes, a phone about 25; the
  measured batch is 3,240 px wide. The spec names no value; without one the view cannot be judged.
- **A block shows the longest form of its name that fits**: full (`Coder r2`, `Inspector`), else
  short (`r2`, `Insp`), else nothing. The short forms are i18n keys like the full ones: Driver
  `Drv`, Investigator `Inv`, Coder rN `rN`, Inspector `Insp`, Review `Rev`, Debugger `Dbg`,
  Conflict resolver `Confl`, Rebase `Reb`, Gate, PR, CI, Verifier `Verif`, Release `Rel`.
- **Steps too short to hold a letter (under 14 px) are drawn as one small block**: alone, 8 px
  wide and bare; several in a row, one 16 px block showing their count (`2`). That block is the
  only one that may be wider than its time, by at most 16 px, taken from its neighbour. Every
  other block keeps its true start and width.
- Blocks are 2 px apart, with no border: the lane's tint is enough on the page's white, as for the
  chips.

### 2. The return's result and the wait after it are not drawn (visual/detail)

The spec carries a return's result (ready, blocked, merged) in the data and then draws nothing of
it, and stops the dashed line "at the join". In the picture the dashed line is an agent that has
finished and waits for the others; in a batch the return *is* the hand-back, and the wait that
matters comes after it: a ready CR waits for the merge, a blocked one for the user. That wait is
what the user most needs to see, and the spec hides it.

Proposed:

- At a CR's return, the lane shows the result as the existing state badge (`ready`, `blocked`),
  not restyled, then the dashed line.
- The dashed line runs to the lane's next start; with none, to the CR's end, where the existing
  `merged` badge stands (the end is already known: `core/cr_times.ended`); with neither, to the
  "now" line. So a blocked lane reads "blocked, waiting 43 min" up to now.
- A wait wide enough carries its duration in words on the line (`waited 36 min`, `waiting 43 min`).
  When the gap is too narrow for the result badge, the badge is dropped and the tooltip keeps it.
- The stack driver's and a QA driver's lanes have no result: dashed between two runs, nothing
  after the last.

### 3. A left column of names costs the phone its width (visual/detail)

The spec says only that names "stay readable while scrolled", and the Gantt's answer is a sticky
left column of 220 to 240 px: on a 375 px phone that leaves about 150 px of time, six minutes at a
readable scale. The picture has no such column: each name sits above its lane's blocks.

Proposed: the lane's name is a head line above its track, at the lane's first start, held at the
view's left edge while the view is scrolled (`position: sticky`). It costs no width at any size,
and desktop and phone are the same layout, as Q7 asks. The head holds a small square in the lane's
colour, the CR chip, the one-line title (ellipsis, whole in `title`) and, for a CR, its state badge
(`badge(c)`, the Graph's). The lead's head says "Foreman" or "Chief of Staff"; the stack driver's
and a QA driver's their name and unit.

### 4. Curves cross every lane between the lead and theirs (visual/detail)

In the picture the three curves fall through empty space. In a batch a start at 09:43 for the
seventh lane falls across six lanes that have blocks at that time; with retakes a batch draws
twenty or more such lines.

Proposed, on the Graph's own rule for arrows:

- curves are drawn behind the blocks (blocks are opaque), 1.5 px, in the lane's colour at half
  strength;
- hover or focus on a lane lights its curves at full strength and dims the others; unlike the
  Graph they stay behind the blocks, so no label is ever covered;
- a start is a hollow point on the lead's line, a return a filled point in the lane's colour.

This is also what the per-agent colour (Q5) is for here: following a curve from the lead to its
lane. Six lane colours cycle; two lanes of the same colour are six rows apart.

### 5. The lane colours need a rule (visual/detail)

- **Two tokens per lane colour**, six pairs: `--lane-1`...`--lane-6` (the text of a block, the
  curve, the dashed line) and `--lane-1-tint`...`--lane-6-tint` (a block's fill). The lead takes
  `--accent`. The prototype's values give a contrast of 5.2 to 5.4 between a block's text and its
  fill. They are a block's fill and a line only, never a dot, an icon or a badge: those stay the
  states'.
- A state is never told by a lane's colour: it is the state badge, with its icon and word.
- `DESIGN.md` forbids a colour in a view sheet's custom property and the board's
  `Content-Security-Policy` forbids a `style` attribute: the lane's colour comes from a class
  (`l1`...`l6`, with `currentColor`), and a block's place and width go through `data-vars`, as the
  charts do.

### 6. The running block does not stand out (visual/detail)

The spec says only that the open block "runs to the now line". Proposed: the open block touches
the line with square right corners, carries a point on the line (a slow pulse, none under
`prefers-reduced-motion`), and its label adds the time run so far (`Coder r1 · 47 min`). The "now"
line is in `--accent` with a pill above it.

### 7. A stack or QA run's block repeats the lane's name (visual/detail)

Those lanes record no step, so the one block would say "Stack driver" under a head that says
"Stack driver". Proposed: the block's label is its duration (`7 min`). Its tooltip says that the
end is the moment the steering session cleared the agent, which can be later than the agent's own
end (the spec's own limit, now told to the reader).

### 8. The count (visual/detail)

- A closed group's chip always reads `n/n`: it says a group closed, nothing more. It stays, as Q3
  decided, on the lead's line right after the group's last return. The open group's chip sits on
  the lead's line just before "now" (`5/10`), not on the line itself.
- The count is of runs, not agents (a second take counts again): the chip's tooltip says so in
  words ("5 of the 10 runs started since 08:02 have returned").
- The chip is the plain grey `.tag`, with no new variant.
- The lead's line is solid while a group is open and dotted between two groups.

### 9. Hover does not exist on a phone (visual/detail)

The spec gives a block's times "on hover or focus". Proposed, on the Dashboard's rule ("a value is
read on hover, on focus and on a tap"): one read-out line under the view shows the pointed,
focused or tapped block (`CR-144 · Inspector · 10:16 → now · 8 min`; a block that counts several short steps lists each
with its time). The `title` stays for desktop. For the keyboard, the view is one tab
stop and the arrow keys move from block to block, so a batch does not add sixty tab stops.

### 10. Once scrolled back, "now" is lost (visual/detail)

Proposed: while the "now" line is out of view, a `now →` chip at the view's top right scrolls back
to it. It is a way back, not a zoom or a range control (those stay out of scope). The view has 44 px
of air after the "now" line, so the line and its points are not cut by the box's edge.

### 11. Five tabs do not fit a phone (visual/detail)

Kanban, Graph, Timeline, Gantt, Time cards need about 356 px in English and more in French
("Chronologie", "Fiches de temps") for the 343 px a 375 px phone leaves. Proposed: on a phone the
tab bar scrolls sideways on one line, the open tab brought into view. `DESIGN.md`'s "The Batch page
on a phone" gains that line.

### 12. Smaller points (visual/detail)

- Lane height 62 px (head 20, track 26), the lead's 52: nine lanes fit a desktop screen under the
  figures.
- A lane's row is separated by a hairline (`--line2`); the axis has a quarter-hour grid, the hours
  stronger.
- Blocks, heads and the `now →` chip show the accent focus ring.
- Build the lanes as HTML (buttons for blocks, a link for a CR's head) over one SVG for the grid,
  the lead's line and the curves, so each block has a real name for a screen reader; the Gantt's
  all-SVG, `aria-hidden` drawing would leave this view silent.

## Points for the user

### D1. Axis labels: clock time, not time back from now (decision: departs from the picture)

The spec labels the axis as the picture does (`−15 min`, `−2 h`). The picture covers 45 seconds; a
batch covers hours. Back-from-now labels move at every update, read badly far from now (`−3 h 45`),
and match nothing else on the board: the Gantt beside it, the tooltips, the PRs and the History all
speak clock time.

**Recommended:** quarter-hour ticks on round clock times in local time (`09:15`), the hours
stronger, the day on the first label and after a fold (`8 Dec · 08:00`), and the pill `now 10:24`.
Elapsed time stays where it helps: on the running block and on a wait. Other: keep the picture's
labels. The prototype shows both.

### D2. Fold a long pause (decision: changes Q4, "pauses at real width")

At a scale where steps are readable, a batch paused for the night is 13 hours of nothing: about
9,400 px, eight desktop screens or twenty-eight phone screens to swipe through between yesterday's
lanes and today's.

**Recommended:** a recorded pause of the batch (`pause` to `reopen`, events already read; one more
field in `timeline`) longer than 30 minutes is folded to a fixed 150 px hatched band that says
`paused 13 h 08` and its two clock times; everything else keeps the fixed scale and its real width,
waits included. A shorter pause is the same band at its real width. Other: real width as accepted,
with the same band so the empty stretch is at least explained. The prototype shows both.

A long stretch with no recorded pause (nobody running, batch not paused) is not folded in this
proposal: it is real waiting, and the dashed lines across it say whose.

### D3. Dark (decision: scope)

The board ships light only (`color-scheme: light`, no dark token). The prototype's dark view is a
sketch asked for by this review's brief, with invented values. **Recommended:** no dark theme in
this CR; if one is wanted it is a change request of its own, for every page.

## Looked at and not proposed

- **Marks for the asks on the lead lane** (the other option of Q2): an ask follows a hand-back
  within a minute, so its mark would sit on the return's point; the result badge already says why
  the lane waits. Q2 stands.
- **Colour by state instead of by agent**: Q5 stands; the state is given by the badges (points 2
  and 3).
- **Hiding or shrinking the lanes of ended CRs**: once scrolled to now, an ended CR's lane is a
  name over an empty row. Q1 keeps a lane for the whole batch, and a row that changes height while
  the view scrolls would be worse.
- **Timeline and Gantt** are now two tabs with a time axis (the Gantt: a CR's states; the Timeline:
  agents and steps). Whether both should stay is a question for after the Timeline has been used,
  not for this CR.

## Checked on the prototype

Rendered in a headless browser at 1280 px and 390 px, light and dark, at "now" and scrolled to the
batch's start, and with the pause at its real width: the page does not scroll sideways, the names
hold at the left edge, and every block shows a whole form of its name or none. Not checked: a real
batch's data, a touch device, a screen reader. The arrow-key moves of point 9 are proposed, not
built in the prototype.
