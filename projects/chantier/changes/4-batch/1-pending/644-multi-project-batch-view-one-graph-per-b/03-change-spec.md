# Web: Batches page, one graph column per running batch

Destination: running batch `batch-36`. Written from `02-answers.md` (2026-12-15), against the code
at `d0fb8230` on `main`. Paths below that start with `js/`, `css/` or `DESIGN.md` are under
`skills/chantier/scripts/cli/src/chantier/clients/web/`; tests are in
`skills/chantier/scripts/cli/tests/`.

## Goal

With several projects running batches on one planning surface, the user has no single place to see
them all: the Batch page shows one project's batch. The user wants one page, under "All projects",
where each running or paused batch is a column holding its graph, the columns side by side, each
staying on its CRs in progress by itself, and each movable with the mouse.

## What the user gets

### The page and its place (Q1)

- A new page in the menu of "All projects", right below "Notifications", so between Notifications
  and History there.
- It exists on "All projects" only: no entry in a single project's menu (sidebar or phone bar), and
  no tab of the Batch page. A surface with one project has no "All projects", so no such page.
- This text calls it "Batches", the name of the intent; see question 1 for the words.

### The columns (Q2, Q8)

- One column per batch that is running or paused, over every project of the surface.
- A project with no open batch has no column. A closed batch never shows: its column goes when the
  batch closes, and a column appears when a batch opens, with no reload.
- With no open batch in any project, the page shows one sentence that says so, and no row.
- Fixed order: the project picker's order, then the batch number within a project. No reorder and no
  hide.

### A column's head (Q3)

- Title: the project and the batch, `chantier · batch-36`. It is a link: a click opens that
  project's Batch page.
- The batch's state, running or paused, with its icon and its word.
- The CRs merged of the total, and what the batch has spent.
- The "Recentre" button (below).
- The head stays in view while the column's graph scrolls.

### A column's body

- The batch's graph only, as on the Batch page's Graph tab: the bands (Finished, In progress,
  Coming), the arrows, the light on hover, and a click on a card that opens that CR's panel. No other
  tab.
- A batch with no CR yet shows its head and the sentence the Batch page already uses
  (`batch.no_cr_yet`), with no graph.

### Centring (Q4, Q5)

- A column in follow mode, its first state, puts the middle of the "In progress" band at the middle
  of its scroll box.
- With no CR in progress (batch paused, all queued or all finished):

  | The batch has | What is put at the middle of the box |
  | --- | --- |
  | finished and queued CRs | the boundary between Finished and Coming: where the finished CRs stop and the first queued one begins |
  | finished CRs, no queued one | the bottom of the last finished CR |
  | queued CRs, no finished one | the top of the first queued CR |

- The scroll stops at the graph's two ends: no blank space is added to reach an exact centre.
- The column centres again by itself when its tasks in progress change: a CR starts, merges, or
  changes state. A live update that changes none of this (a cost, an age) does not move it.
- A drag of a column by the user suspends the centring of that column only. The others go on.
- "Recentre" puts the column back in follow mode and centres it at once. The button is **per column,
  in the column's head** (the spec-writer's call, left to it by Q4). It shows while the column's
  centring is suspended, and its place in the head is kept when it does not show, so the head never
  shifts.
- The suspension lasts while the page is open. Coming back to the page starts every column in follow
  mode.

### Moving around (Q6)

- Each column scrolls vertically in its own box. The row of columns scrolls horizontally as a whole.
- A mouse or pen drag on a column's background moves that column vertically and the row
  horizontally, in the same gesture.
- The drag follows the rules of `js/ui/pan-drag.js`: it never starts on a card, a link or a button; a
  drag that moved opens nothing; a finger scrolls natively.

### Widths (Q7)

- Each column has a fixed reading width. The row overflows and scrolls horizontally.
- On a phone a column takes the screen's width and the row snaps to it, the next columns beside it.
- The page itself never scrolls sideways, at any width: only the row does (the narrow-screen rules
  of CR-634).

## What changes, area by area

How to write the code is the Coder's. The points below are the facts of today's code the change
meets, and what has to be true after it.

### The menu and the address

- `js/views/registry.js`: one new entry right after `inbox`, id `batches`, with an `overview` module
  and no `module`. It is the first entry of that kind, and today's code assumes each entry has a
  `module`:
  - `moduleFor` gives `undefined` for it on a project, and `js/ui/host.js` would then show "Loading"
    for ever;
  - `shown` in `js/ui/sidebar.js` (used by `js/ui/bottombar.js` too) lists every entry on a project.
    An entry with no `module` is hidden there, in both menus.
- `js/core/router.js`, `settle`: the reverse of today's rule is added. An address, a browser "back"
  or a pick in the project picker that puts this page on a single project lands on that project's
  Home.
- `js/main.js`: no delegated link goes to a project and a view together today. The title of a column
  does. It is a real link with an address (`router.href`), so the middle click and "copy the link"
  work, and it passes the same `confirmLeave` guard as the others.

### The data

- No change on the server, its API or the CLI. The `board` topic, always subscribed, tells which
  projects have an open batch; the `project` topic gives a project's batch and rows, and the public
  read key may already open it.
- While the page is open, the client subscribes to the `project` topic of each project with an open
  batch, and drops the subscription when the batch closes or the page is left. Each record goes
  through `withLive` (`js/model/live.js`), so that the spend is the live figure, the same as on the
  Batch page. `js/views/activity-feed.js` is the precedent.
- A connection holds at most 32 subscriptions (`MAX_SUBS`). Beyond what the page can open, or when one
  project's subscription is refused or late, that column still shows its head from the `board` line
  and one line saying its graph is not there (the refusal's text, or "Loading"). The other columns
  are not touched.
- The board gives one open batch per project today. The order by batch number within a project is
  kept in the sort; giving several is not in this change.

### The page

- A new view module (`js/views/batches.js`) and its sheet (`css/views/batches.css`, linked like the
  others), and what they need of these files:
  - `js/views/batch-graph.js` and `css/views/batch-graph.css`: the graph is shared with the Batch
    page, never copied. Today it is written for one graph per page: `drawEdges` takes the first graph
    of its root, `lit` is one id for the whole module, the keys (`data-key`, `data-scroll`) are fixed
    names, and every CSS rule is under `.batch`. With several graphs, each column draws its own
    arrows; a hover lights in its own column only, the same CR number existing in two projects; and
    each column keeps its own scroll and focus through a redraw.
  - `js/ui/pan-drag.js`: today a drag moves one box on both axes, and is refused when that box fits.
    It must be able to move the column vertically and the row horizontally, work when only one of the
    two overflows, and tell the page that a drag moved. The existing views keep their behaviour.
  - `js/core/paint.js` replaces the markup at each redraw, then restores the scrolls: the centring
    comes after the restore. A suspended column keeps its place through a redraw, and a drag in
    progress is not lost to one.
  - A column in follow mode also centres again when its box changes size (window, phone turned) or the
    fonts arrive, at the moments the arrows are drawn again.
- The page fills the height of the window, as Triage does (`css/shell.css`): the columns end at the
  window's end, or at the top of the phone's bar, and the page does not scroll to reach the bottom of
  a column.
- The row can also be moved without a mouse drag, by the shared means of `js/ui/pan.js` (its buttons,
  Shift and the wheel, the arrow keys). A bare vertical wheel over a column scrolls that column.
- Layout steps: the two that exist (760 px and 960 px, by the page's own width), no third one.

### The CR's panel, opened from "All projects"

- Today a CR's number opens nothing on "All projects": `js/ui/open.js` looks the CR up in the shown
  project's record, which is empty there, and `js/panel/panel.js` closes a panel whose project is not
  the one shown.
- From a column, a click on a card opens the panel of that CR of **that column's project**: its
  record, batch and files are that project's. It stays open on this page through live updates, and
  closes when the page is left. `js/panel/load.js` already reads by project.
- The other "All projects" pages keep their behaviour: a CR's number opens nothing there.

### Words

- Every new string in English and French (`js/i18n/en.js`, `fr.js`, or their batch files): the menu's
  entry, the empty sentence, "Recentre", the "graph not there" line, the labels for screen readers.
  Existing words are reused where they say the same thing.

### `DESIGN.md`

Read first, and kept true in the same PR:

- a new section for this page: its columns, width, head, centring, "Recentre", drag and phone layout;
- the menu: an entry can exist on "All projects" only;
- the graph's "never scrolls by itself again" rule: it stays for the Batch page's Graph tab, and is
  said to be that tab's;
- the rule that a CR opens nothing on "All projects": this page is the exception;
- the drag: one gesture can move two boxes;
- any token added goes in its table. No new colour is expected.

### Docs and captures

- `docs/web-board.md`: a section for the page after Notifications, with its picture; the list of
  menu entries and the phone's list kept true.
- `scripts/docs_screenshots.py`: a step for the page, so that `just docs-screenshots`,
  `just docs-screenshots-pr` and `scripts/web_narrow_audit.py` cover it.
- The demo surface (`docs/demo/projects/`) has one open batch only (`shop-api`, `batch-03`); the
  picture needs at least two (question 4).

## Decisions

| From | Decision | Where above |
| --- | --- | --- |
| Q1 | A page of "All projects" only, right below Notifications; not in a project's menu, not a tab | The page and its place |
| Q2 | One column per running or paused batch; none for a project without one; never a closed one; one sentence when there is none | The columns |
| Q3 | Head: project and batch, state, merged of total, spent; the title opens that project's Batch page | A column's head |
| Q4 | Centred on In progress, again at each change; a drag suspends that column; "Recentre" resumes, per column | Centring |
| Q5 | Nothing in progress: the Finished/Coming boundary, else the last finished CR's bottom, else the first queued CR's top | Centring |
| Q6 | Vertical scroll per column, horizontal for the row; a mouse or pen drag does both, by `pan-drag.js`'s rules | Moving around |
| Q7 | Fixed reading width; on a phone the screen's width with snap; the page never scrolls sideways | Widths |
| Q8 | The picker's order, then the batch number; no reorder, no hide | The columns |
| Intent | Graph only, with its bands, arrows, hover and card opening; `DESIGN.md` true; before and after screenshots with at least two columns | A column's body; `DESIGN.md`; Evidence |

## Out of scope

- Reordering or hiding columns: later, only if the use asks for it.
- The other tabs (List, Timeline, Gantt and the rest) in a column.
- Closed batches, and any filter or search on this page.
- Several open batches per project: the server gives one.
- Any change to the server, its API, the CLI or the record.
- Any action on a batch from this page.
- A dark theme for the board.
- The Batch page's own behaviour, which stays the same.

## Evidence

Tests read the shipped files at the head under test, not a copy. They stay few, parametrized and
fast, in the existing files where one fits.

1. **Menu and address** (`test_board_web_menu.py`): on "All projects" the order is Notifications,
   Batches, History; the entry is not in a project's sidebar nor phone bar; the page's address on a
   project lands on its Home.
2. **Columns**: for a prepared board of four projects (running, paused, closed batch only, none),
   two columns in the picker's order; with none open, the empty sentence and no row.
3. **Centring**: the target chosen for each case of the table above and for a batch with CRs in
   progress; a drag suspends its column only; "Recentre" resumes it; an update that changes no state
   does not move a column.
4. **Graphs side by side**: with the same CR number in two projects, the keys are unique, the hover
   lights one column, each column has its arrows, and a click opens the CR of the right project. The
   existing graph, drag and layout tests stay green (`test_board_graph_arrows.py`,
   `test_board_pan_web.py`, `test_board_design.py`, `test_board_layout_steps.py`).
5. **In a real browser**, on the demo with two open batches, reported by the Verifier at the pushed
   head:
   - each column opens centred on its In progress band;
   - a CR that changes state moves a following column and leaves a dragged one in place;
   - one diagonal drag on the background moves the column and the row, and opens nothing at its end;
   - a drag started on a card does not move anything;
   - "Recentre" brings the column back;
   - the title opens the project's Batch page; a card opens its panel, which stays open through a
     live update;
   - at a phone's width, one column fills the screen and the row snaps.
6. **Narrow widths**: `scripts/web_narrow_audit.py --widths 375,600,760,900,1100` exits 0 with the new
   step included.
7. **Screenshots** in the PR, by `.agents/guidelines/screenshots.guidelines.md`: before (the menu of
   "All projects" with no such entry) and after (the page with at least two columns), wide and at a
   phone's width, each with its SHA, with no username and no home folder. Light or dark:
   question 3.
8. **Gates**: `just check` green on the PR's jobs; the long gate `scenario` (the pipeline's ubuntu job,
   and the local run on Windows before the PR is called ready to merge), the web client being part of
   the CLI's package.

## Questions for the Chief of Staff

1. **The page's name in the menu.** The answers name the place, not the words. Proposed: "Batches" in
   English and "Batchs" in French, close to the project's own "Batch" entry. Is that right?
2. **What suspends a column's centring, beside a drag?** Q4 says "a drag". A wheel, the keyboard, and
   on a phone a finger (which never makes a drag) also move a column; if they do not suspend it, the
   column jumps back under the reader at the next change, and on a phone there is no way to hold it.
   Proposed: any vertical scroll by the user suspends it, as a drag does. Is that right?
3. **Dark screenshots.** The intent asks for light and dark. The board has no dark theme today, and
   the screenshots guideline says light only until it has one. Proposed: light only in this PR. Is
   that right?
4. **The second open batch of the demo.** The published demo has one. (a) Give a second project an
   open batch in `docs/demo/`, which changes the pictures of Home and others, made again in the same
   PR. (b) Let the capture script add it in its own copy, for this page only. Proposed: (b), the
   smaller change. Which one?
