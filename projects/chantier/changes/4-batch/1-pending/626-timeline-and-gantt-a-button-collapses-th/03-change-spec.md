# Timeline and Gantt: a button collapses the CR column

Short name: `column-collapse`. Destination: the running (paused) batch batch-35, first of two,
before `phone-views` (column-collapse-Q2).

## Goal

On the Timeline and the Gantt of a live batch, the left column (the Gantt's two-line CR rows, the
Timeline's lane heads) takes much room, above all on a phone. A button in each view collapses it so
that only the CR-xxx chip stays; on a phone it starts collapsed, and a tap on a collapsed CR says
which task it is (its title) in a tooltip (column-collapse-Q1). The whole-screen view with its
gestures is the next CR, `phone-views`, not this one.

## What changes

All of it is in the web client, `skills/chantier/scripts/cli/src/chantier/clients/web/`. Its
`DESIGN.md` is read first and kept true (AGENTS.md).

### 1. The choice: one, shared, kept in the browser

- One state, "column open" or "column collapsed", shared by the Timeline and the Gantt: collapsing it
  on one view collapses it on the other.
- Kept in the browser through the store's `pref` / `setPref` (`js/core/store.js`, the only module
  that writes `localStorage`), under one new key (for instance `chantier.crColumn`, values `open` /
  `collapsed`). A read or write that throws (a private window, storage off) leaves the choice to the
  page's life, as `js/inbox/marks.js` does; the page never breaks for it.
- With no kept choice, the default is by width, whatever the pointer: collapsed at 760px or less (the
  board's phone breakpoint, `--phone-max` in `css/tokens.css`, the same media query as
  `defaultTab()` in `js/core/store.js`), open above. On a desktop window narrowed to 760px or less
  with a mouse, this default is the one change beside the button.
- Once the user presses the button, that choice is kept and wins over the width default.

### 2. The button

- Offered at every width, on the Timeline and on the Gantt of a live batch, in each view's control
  bar (`.vbar`), beside the pan and zoom group that `panControls()` writes (`js/ui/pan.js`), in the
  same `tag off` style as those buttons. It is a real `<button type="button">`, reachable with the
  keyboard, with `aria-pressed` (or `aria-expanded`) saying the state, and an `aria-label` and
  `title` that say what a press does ("Collapse the CR column" / "Expand the CR column"), in English
  and French (`js/i18n/en-batch.js`, `js/i18n/fr-batch.js`).
- A press flips the shared state, keeps it (section 1) and redraws the view; the scroll place and
  the zoom are kept as far as the narrower or wider column allows.
- The Kanban has no left column: no button and no change there. The Graph and the time cards are
  not touched.

### 3. The collapsed Gantt (`js/views/batch-gantt.js`, `css/views/batch-gantt.css`)

- Each row (`row(c)`) shows the CR chip alone (`tag cr`): no state badge, no PR number, no title
  line. The left column (`.gt`'s first grid column, today `240px`, and the matching `width`
  formula) narrows to the chip's width plus its padding; the time area takes the room freed.
- The bars stay aligned with their rows: the SVG is already drawn from the rows' measured places in
  `after()`, so it is drawn again after the switch.
- The row keeps its `data-id`, its `data-open` (`opener(crKey(c), 'gantt-')`) and its light on hover.
- Open, the Gantt is exactly as today.

### 4. The collapsed Timeline (`js/views/batch-timeline-lanes.js`, `js/views/batch-timeline.js`, `css/views/batch-timeline.css`)

- A CR lane's head (`head()`, the `.lhead[role="link"]`) shows its colour square and the CR chip
  alone: no title (`.nm`), no state badge.
- A lane with no CR number (the lead's head in `leadHead()`, the stack driver, the QA drivers)
  keeps its colour square alone: no name, no sub-label.
- A head's sticky place and its set-back near "now" (`HEAD_MAX`, the `left` of `head()`) are
  computed from the collapsed head's width when collapsed, so a head still never ends past the
  canvas.
- The keyboard stays as today: the heads stay in the one-tab-stop arrow navigation (`data-nav`), and
  Enter on a CR's head opens its folder.
- Open, the Timeline is exactly as today.

### 5. The tooltip of a collapsed head, and the taps

- A collapsed CR head (Gantt row or Timeline head) has a tooltip that names the task: the CR's
  title. A collapsed head of a lane with no CR number names its full name (the steering session's
  word, "Stack driver", "QA driver" with its unit), as the open head writes it.
- The tooltip is the board's own `role="tooltip"` element and style: on the Gantt, the existing one
  (`js/views/batch-gantt-tip.js`, `.gt-tip`), placed beside the head and kept inside the box and the
  window as its bar tips are; on the Timeline, the same element and style added to that view (it has
  none today: its blocks use the read-out line and native `title`). How the code shares it is left
  to the Coder.
- A touch (`pointerType === 'touch'`) on a collapsed CR head:
  - the first tap shows the tooltip with the CR's title and opens nothing;
  - a second tap on the same CR opens its folder, as today;
  - a tap on another CR head moves the tooltip there and opens nothing;
  - a press elsewhere closes the tooltip (as the Gantt's tooltip does today).
- A collapsed head of a lane with no CR number: a tap shows its full name in the same tooltip; it
  opens nothing (it opens nothing today).
- A mouse click on a collapsed CR head and Enter on a focused one still open the folder at once.
  A mouse's (or a pen's) hover over a collapsed head shows the same tooltip; leaving it closes it.
- On an open column a tap opens the folder at once, as today: the two-tap rule holds only while the
  column is collapsed.
- The folder opening stays `js/ui/open.js`'s (`data-open`, `bindOpen`); the first tap of a touch on
  a collapsed head must not reach it.

### 6. DESIGN.md

`clients/web/DESIGN.md`, sections "The Batch Timeline", "The Batch Gantt" and "The Batch views:
height, navigation and zoom", say: the button and where it sits, the one shared choice kept in the
browser, the width default (collapsed at 760px or less, open above), what a collapsed head shows on
each view, the tooltip, the two-tap rule on a touch and its exceptions (mouse, Enter, open column),
and that the Kanban has none.

### 7. Tests (`skills/chantier/scripts/cli/tests/`)

The board's tests read the shipped files (`test_board_gantt_web.py`, `test_board_timeline_web.py`,
`test_board_pan_web.py` style). Kept few and parametrized (AGENTS.md: `just test` stays fast):

- each new word is in both languages (`en-batch.js`, `fr-batch.js`);
- the Gantt and the Timeline each write the button, and the choice is read and written only through
  `pref` / `setPref` under the one key;
- the width default uses the 760px breakpoint;
- `DESIGN.md` holds the new rules (the existing `test_the_design_file_holds_…` pattern).

Each check reads the shipped file at the head under test, never a copy.

## Decisions (from `02-answers.md`, none dropped)

1. Collapsed by default on a phone, only "CR-xxx" stays; open elsewhere; the choice is kept in the
   browser; a tap on a collapsed CR shows a tooltip naming the task (column-collapse-Q1).
2. Two CRs: this one (the collapse) first, `phone-views` (whole screen and gestures) after
   (column-collapse-Q2).
3. The button is offered at every width on the Timeline and the Gantt; "open elsewhere" means open
   by default.
4. Collapsed by default at 760px or less whatever the pointer, open above; on a desktop window
   narrowed with a mouse this is the one change beside the button.
5. Timeline lanes with no CR number (the lead, the stack driver, the QA drivers): collapsed, they
   keep their colour square alone; a tap shows their full name in the same tooltip.
6. One choice, shared by the Timeline and the Gantt, kept in the browser.
7. A tap on a collapsed CR: the first shows the tooltip (the title) and opens nothing; a second tap
   on the same CR opens its folder as today; a tap on another CR moves the tooltip there; on an open
   column a tap opens the folder at once. Enter on a focused CR and a mouse click still open the
   folder; a mouse's hover on a collapsed head shows the title.
8. The Kanban has no left column and no change.
9. Acceptance: the Verifier proves it on a touch emulation; the PR says "not tried on a real phone";
   the user tries it on their phone before their yes to merge.
10. Spec critic: none (small, no touch gesture).

## Out of scope

- The whole-screen view and its gestures (`phone-views`, the next CR).
- The Kanban, the Graph, the time cards, a closed batch's record.
- Any change to the server, the CLI, the cards or the record: this is the web client only.
- A new colour or token (the button and tooltip reuse the board's existing styles).

## Evidence

- `just check` green at the PR's head (the `check` jobs of the three systems), the web frame's Biome
  included. The web client ships in the CLI's package, so the long gate is owed: the pipeline's
  `just scenario (ubuntu-latest)` green at the PR's head, and the local `chantier gate <cr>
  scenario` on Windows before "ready to merge" when AGENTS.md puts that run on this CR (always in a
  parallel or series batch; in a stack batch only on the top of its part).
- The Verifier, at the pushed head, on the demo folder (`docs/demo/`, clock fixed), with Chromium's
  touch emulation at the phone size (375x812) and at the laptop size (1400x860), proves:
  - phone, no kept choice: both views open collapsed (chip only; the Timeline's agent lanes square
    only); first tap on a CR shows its title and no panel opens; second tap on it opens the folder;
    a tap on another CR moves the tooltip; a tap elsewhere closes it; a tap on an agent lane shows
    its full name;
  - laptop, no kept choice: both views open as today; the button collapses both (switch tab to
    check the sharing); a mouse hover shows the title; a click opens the folder at once; Enter on a
    focused head opens it;
  - the choice survives a reload; on an open column a tap opens the folder at once;
  - the Gantt's bars stay aligned with their rows after each switch.
- Screenshots (`.agents/guidelines/screenshots.guidelines.md`): before and after of
  `batch-timeline` and `batch-gantt`, phone and laptop, with
  `just docs-screenshots-pr <out> <checkout> batch-timeline,batch-gantt`, in the PR's Deliverables.
- The PR says, in its Deliverables: "not tried on a real phone". The user tries it on their phone
  before their yes to merge.

## Open questions for the Chief of Staff

1. With no kept choice, does the width default follow the window live (a phone turned to landscape
   above 760px, a desktop window dragged across 760px, redraws open or collapsed), or is it read once
   at page load? This specification assumes it is read at each draw of the view; say if not.
2. Once the user presses the button on one device, the kept choice wins at every width in that
   browser (a desktop that collapsed it stays collapsed when widened). Is that the intended reading
   of "kept in the browser", or should the kept choice apply only on the side of 760px where it was
   made?
3. Collapsed, should the Gantt row keep the PR number (a link) beside the chip? The answers say "only
   CR-xxx stays"; this specification drops it; say if the PR link should stay.
