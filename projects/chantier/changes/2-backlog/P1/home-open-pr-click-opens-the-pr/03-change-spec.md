# Home pages: a PR click opens the PR; new layout of both Homes

## Goal

The owner opens a PR in one click from any Home, and finds each block where they look for it
(`intake/request.md`, 2026-12-10, with three annotated screenshots). Two web board pages change:
the all-projects Home (the Overview view, `*`) and a project's Home. Nothing else changes: no
server, topic, op, CLI command or card.

All paths below are under `skills/chantier/scripts/cli/src/chantier/clients/web/` (the web
client); read its `DESIGN.md` first and keep it true (`AGENTS.md`).

## What changes

### 1. All-projects Home: a click on an open PR's line opens the PR

Today `js/views/overview.js`'s `prRow` draws each line of the "Open PRs" block as a
`div.x[data-project]`, so a click opens the project's Home (`js/main.js`'s `[data-project]`
delegate); only the small `#<n>` chip (`a.prlink`) opens the PR.

After:

- A line whose PR has a web address (`safeUrl(c.pr)`) is one link to the PR or MR, drawn as the
  project Home's line is (`js/views/home-prs.js`'s `prRow`): `<a class="x" href="<url>"
  target="_blank" rel="noopener" title="<pr.open | mr.open>">`, with the existing words `pr.open`
  / `mr.open` chosen by `isMergeRequest(url)`. It holds, in today's order, the state chip
  (`prState`), the project's mark (`mark(p.id)`), the CR's number in bold, the one-line title
  (`.ell`) and the PR's number (`prNumber`) as plain text at the right (`span.r`, no longer a
  separate `a.prlink`). The line carries no `data-project`, so a click opens the PR in a new tab
  and never the project. Its `data-key` stays unique per project and CR (`ovr-<project>-<cr>`).
- The CR's number on this line opens nothing of its own: the CR belongs to another project, whose
  folder this page does not open (as the all-projects History, `DESIGN.md` "History").
- A line whose PR has no web address keeps today's behaviour: a `div.x[data-project]` that opens
  the project (see question Q2).
- `mount` keeps a click on a link from reaching a `[data-project]` element (today
  `a.prlink`, which the projects table's CR links still use); the new `a.x` lines need no handler
  of their own. The keyboard: the link is focusable as any link; Enter opens it.
- `css/views/overview.css`: the hover of `.overview a.x` is the project Home's (`.home a.x:hover`,
  `--row-hover`, from `css/views/home.css`, already in scope through `.home`); the rule
  `.overview .x[data-project]` (pointer, hover) stays for the lines with no web address. No new
  token, colour or component.
- The page's note (`overview.note`, `mr.overview.note`, in `js/i18n/en.js`, `fr.js`, `en-mr.js`,
  `fr-mr.js`) says it:
  - en: "One line per project of the surface. A click opens the project; a CR link, or a line of
    Open PRs, opens the PR to review." (MR: "… opens the MR to review.")
  - fr: "Une ligne par projet de la surface. Un clic ouvre le projet ; un lien CR, ou une ligne
    des PR ouvertes, ouvre la PR à revoir." (MR: "… des MR ouvertes, ouvre la MR à revoir.")
  The two languages keep the same keys.

### 2. All-projects Home: new layout

Today, in `overview.js`'s `render`: the projects table (or the phone's cards), the note, then the
`.home .blocks` grid holding Open PRs (`.side`, 5/12), Recent activity (`.wide`, 7/12) and the
surface's Project card (`surfaceBlock`, `.pjt`, full width) at the bottom.

After, from the top:

1. The Project card (`surfaceBlock(state)`: Path, Upstream), right under the page's title, full
   width, above the projects table (and above the phone's cards). It is drawn outside the
   `.blocks` grid and keeps its look (`css/views/home-project.css`'s `.pjt`, not scoped to
   `.home`); a space under it separates it from the table, with an existing spacing token.
2. The projects table (phone: the cards), then the note, as today.
3. The `.blocks` grid: Recent activity on the left, wide (`.wide`, 7/12), then Open PRs on the
   right, narrow (`.side`, 5/12). Each card keeps its width: only the order of the two calls in
   `render` changes (`activityBlock` before `prsBlock`).

On a phone (760px or less) the grid is one column, as today, in that same order: Project card,
cards, note, Recent activity, Open PRs.

### 3. A project's Home: new layout

Today, in `js/views/home.js`'s `render`, under the four tiles: the Project card full width
(`.pjt`'s `grid-column: 1 / -1`), then Current batch (`.wide`) beside Open PRs (`.side`), then
Recent activity (`.wide`) beside Pipeline and Last merged (`.side`), then Earlier batches
(`.wide`) alone at the bottom left.

After, under the tiles, three rows of the same 12-column grid, left 7/12 (`.wide`) and right
5/12 (`.side`), the present unequal split kept, never 50/50:

| Left, wide (7/12) | Right, narrow (5/12) |
|---|---|
| Project card (`projectBlock`) | Open PRs (`prsBlock`, with its blocked CRs under it) |
| Current batch (`batchBlock`) | Earlier batches (`historyBlock`) |
| Recent activity (`activityBlock`) | Pipeline and Last merged (`backlogBlock`) |

- `render` calls the blocks in that reading order: `projectBlock`, `prsBlock`, `batchBlock`,
  `historyBlock`, `activityBlock`, `backlogBlock`.
- `js/views/home-history.js`: Earlier batches becomes `block side` (was `block wide`).
- The Project card on a project's Home spans the left column (7/12) instead of the full width:
  `css/views/home-project.css` splits today's shared rule so `.home .pjt` no longer sets
  `grid-column: 1 / -1` (its `.wide` class gives the span), while the all-projects card, now
  outside the grid, keeps its full width. Its border, padding and background stay as they are.
- When the page has no current project (`projectBlock` returns nothing), the row's right block
  (Open PRs) is still drawn; the grid's auto-placement may then put it on the left: accepted, as
  today's page has the same case.
- On a phone the grid is one column, as today, in the reading order above: Project card, Open
  PRs, Current batch, Earlier batches, Recent activity, Pipeline and Last merged (see question Q1).
- `css/views/home.css`'s header comment names the new order.

### 4. `DESIGN.md`

- "All projects' Home blocks": the Project card above the table, full width; under the table,
  Recent activity on the left (7/12) and Open PRs on the right (5/12); a line with a web address
  is one link to the PR (the project Home's line), with the project's mark, and a line with none
  opens the project.
- A short paragraph (in that section or a new "A project's Home blocks" section beside "Home's
  attention tiles") holding the project Home's three rows, left 7/12 and right 5/12, as the table
  of section 3.

## Decisions (from `02-answers.md` and the owner's answers in `intake/request.md`)

- A click on an open PR's line of the all-projects Home opens the PR directly (request,
  2026-12-10).
- A project's Home, under the tiles: Project card | Open PRs; Current batch | Earlier batches;
  Recent activity | Pipeline and Last merged; the columns keep their unequal split, 7/12 and 5/12,
  not 50/50 ("en gardant bien la division qui n'est pas a 50% horizontalement").
- All-projects Home: Recent activity on the left, wide (7/12), Open PRs on the right, narrow
  (5/12), each card keeping its width as on a project's Home (ask tool).
- All-projects Home: the Project card right under the title, full width, above the projects table
  (ask tool).
- home-Q1 (2026-12-11): grilled enough; specified for the running batch, batch-35. No spec critic
  (layout and one click, one area).

## Out of scope

- The projects table's lines and the phone's project cards: a click still opens the project; the
  table's CR links (`a.prlink`) still open the PR.
- The project Home's Open PRs line (already a link to the PR, its CR number opening the CR's
  folder) and its blocked CRs.
- The blocks' content: which PRs, events, batches and figures they show, and their counts.
- The tiles, the other views, the server, the `board` topic and its fields (`open_prs`,
  `activity`), the CLI and the cards.
- Any new token, colour, size or component.

## Evidence

- `just check` green (Biome on the web client, the tests), and `just check-changed <base>` for the
  workers.
- A test of the web client's sources, in the style of `tests/test_board_phone.py` and
  `tests/test_board_design.py` (reading the shipped files at the head under test, not a copy):
  - `js/views/overview.js`: the open PR line with a web address is an `a` with `class="x"`,
    `href`, `target="_blank"`, `rel="noopener"`, and no `data-project`; `render` draws
    `surfaceBlock` before the table, and `activityBlock` before `prsBlock`.
  - `js/views/home.js`: `render` calls the six blocks in the order `projectBlock`, `prsBlock`,
    `batchBlock`, `historyBlock`, `activityBlock`, `backlogBlock`.
  - `js/views/home-history.js` draws `block side`; `css/views/home.css` keeps `.home .wide` at
    `span 7` and `.home .side` at `span 5`; `css/views/home-project.css` gives `.home .pjt` no
    `grid-column: 1 / -1`.
  - The four note keys hold the new words, en and fr, PR and MR.
- In a browser on the demo (`scripts/docs_screenshots.py`): on `*`, a click on an Open PRs line
  opens the PR's address in a new tab and the page stays on All projects; on `shop-api`, the
  blocks sit in the three rows of section 3, left wider than right.
- Screenshots, before and after, by `just docs-screenshots-pr <out> <checkout> home,project`
  (laptop and phone, since the phone order changes), in the PR's Deliverables
  (`.agents/guidelines/screenshots.guidelines.md`).
- No change to the long gate's subjects (CLI, cards, scenario): the web client only. Whether the
  `scenario` long gate is owed follows `AGENTS.md` for a web client change.

## Questions for the Chief of Staff

- Q1. On a phone, the blocks follow the new reading order (Project card, Open PRs, Current batch,
  Earlier batches, Recent activity, Pipeline), so Open PRs and Earlier batches come up and Current
  batch goes down compared with today. Keep that, or keep today's phone order (which needs a
  phone-only order rule in `home.css`)?
- Q2. On the all-projects Home, an open PR line with no web address (a PR recorded as a local
  number): keep it opening the project, as today, or make it open nothing, as on a project's Home?
- Q3. On a project's Home, a long Open PRs list beside the short Project card leaves a blank under
  the Project card before Current batch (each row of the grid takes its taller block's height).
  Accept it, as the owner's table reads, or let each column flow on its own (two stacked columns
  instead of three rows)?
