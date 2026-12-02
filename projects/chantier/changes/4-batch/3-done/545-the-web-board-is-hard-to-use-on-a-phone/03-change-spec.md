# Make the web board usable on a phone: scroll, space, viewport jumps

## Goal

The owner uses the web board on a phone and finds it hardly usable: three pages do not scroll, or
not to their end; several pages waste vertical space; and the viewport jumps back to the top-left
of the page after a refresh or a change (on Triage when a P1 box is collapsed, and on the Batch
view). This CR makes every page of the board but the Batch view's layout and graph usable on a
phone, and removes the jump for every page by one fix at its root. The owner's words are in
`intake/request.md` and are the requirement; this specification lists them out, and decides
nothing that Answer 1, the night's defaults and the Chief of Staff's three answers in
`02-answers.md` leave open.

Phone width means the board's own phone breakpoint, 760px or less (`@media (max-width: 760px)`),
tried at 375 x 812 (the size of `scripts/docs_screenshots.py`'s `phone`).

## Decisions of `02-answers.md`

- **Answer 1 (the owner, 2026-12-01).** The owner's list in `intake/request.md` is the
  requirement; it is explicit and not grilled further. This CR goes in the running batch
  (batch-33).
- **Default: DESIGN.md first.** The web client's `DESIGN.md` is read first and kept true: the
  Driver edits it in the same PR for every rule below that it changes (the sections named in each
  area).
- **Default: phone width only.** The fix is for a phone width. The desktop layout does not change,
  except where the same rule serves both widths.
- **Default and answer 1: Home's tiles.** The five attention tiles of Home become four: the
  only one removed is « Écrit par le board » / "Written by the board"; the four left (to review,
  waiting for you, in grill, next batch) go on one row. No second tile goes; the earlier line
  "the Driver drops the least informative" is void.
- **Default: the root fix.** The viewport jump is fixed at its root (a re-render that resets the
  scroll), not page by page.
- **Default: Triage only.** Sticky column headers and the pinned two-part right column are on
  Triage only.
- **Default and answer 2: History's state view.** It groups by the states the page already
  knows: merged, to review and closed, and a fourth group, "Releases" (the `releases` kind),
  after them.
- **Answer 3: the switch's memory.** The Chronological / By state choice stays in the device's
  preference, like Triage's fold, so a phone user comes back to the same view.
- **Default: words and tests.** Every new word is an i18n key in both languages; tests are
  parametrized, in existing test files.
- **Default: the PR's screenshots** hide the user name, the home folder, the network address and
  any key (floor 8).
- **Default: out of scope and order.** The Batch view's layout and graph are NOT in this CR. It
  goes after CR-544 (the Home page's project block) and before the presentation CR-541.

## What changes, area by area

All paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/` (the web client).
Every colour, size and spacing is a token of `css/tokens.css`; a value that has no token is added
there, with its row in DESIGN.md's token table (`tests/test_board_design.py` fails when they
disagree). A component (card, column, chip) is styled in its own sheet only; a page's sheet only
lays components out.

### 1. The viewport never jumps to the top-left (the root fix, every page)

What the code does today, read at the head of `main`:

- `js/core/paint.js` keeps scroll positions across a redraw, but only for the painted element
  itself and for elements that carry a hand-written `data-scroll` (the Gantt, the journal list and
  the file panel's two scrollers carry one; no other scroller does).
- The scrollers that matter on a phone carry none: `.main` (the page's own scroller, an ancestor
  of the painted `#view`, `css/shell.css`), `.tri` (Triage's three columns, swiped sideways on a
  phone, `css/views/triage.css`), each `.column-body` (`css/components/column.css`), and the Batch
  graph's `.gscroll`. A redraw replaces their markup (`setHtml`), so each comes back at 0: the top
  and the left of the page.
- Collapsing a P1 box (`js/triage/fold.js`'s `toggleFold`, then the store's `update`) repaints the
  whole Triage view.

The change: a redraw keeps the scroll position of every scrolled element the painted markup
contains **and** of the scrollers that contain it (`.main`), whether or not the markup names it,
and puts each back where it was. `js/core/paint.js` is the one place; no view repeats it. A
scroller is told from the next one by the same means the code uses for focus (`data-key`, else
its place), so a redraw that adds or removes a sibling does not give one scroller another's
position. What stays as it is: a move to another view or project goes to the top
(`js/main.js`'s `draw`, `$('.main').scrollTop = 0`), and a redraw of unchanged markup draws
nothing. The fix is proved on the pages the owner named (Triage and the Batch view) and holds for
every page; no page adds a scroll rule of its own for it. The Driver finds, with a phone-size run
before the fix, which scroller is lost on each page, and says so in the PR.

DESIGN.md: a rule under "Rules" says that a redraw keeps every scroll position and that a view
needs no `data-scroll` for it (the existing use of `data-scroll` stays valid or is removed, by the
Driver's choice, with DESIGN.md true to what ships).

### 2. Notifications, PR and Dashboard scroll to their last item (phone)

The owner can scroll the Dashboard but not reach its bottom, and cannot scroll Notifications
(`js/views/inbox.js`, `css/views/inbox.css`) or the PR page (`js/views/prs.js`,
`css/views/prs.css`) at all. Shared causes to check first (a reading of the code, not yet a
proof): the page height is `height: 100vh` on `.app` (`css/shell.css`) and `html, body` are
`overflow: hidden` (`css/base.css`); on a phone the unit `vh` is the screen with the browser's
toolbar hidden, so the bottom of the page, and the last item above the fixed bottom bar
(`.bnav`, `--bar-height`), can sit under the toolbar. The Driver reproduces each of the three at
375 x 812 on a page long enough to scroll, finds the cause of each, fixes it in the shared shell
where the cause is shared (not three page rules), and says in the PR what each cause was.

Done when, on each of the three pages: the page scrolls by touch from any point of its content;
the last item can be scrolled fully into view above the bottom bar; nothing is cut at the
bottom with the browser's toolbar shown or hidden. Every other page keeps working (the same
shell serves them). DESIGN.md: the shell's height and scroll rule is written where "Rules" or the
shell is described.

### 3. Home: four attention tiles on one row (phone)

`js/views/home.js`: `TILES` holds five functions (`reviewTile`, `waitingTile`, `grillTile`,
`nextTile`, `writtenTile`). The "Written by the board" tile (`writtenTile`, `home.written`,
`home.written_sub`, `home.written_none`) is removed, with its i18n keys in `js/i18n/en-write.js`
and `js/i18n/fr-write.js` (no key left unused, none missing in either language) and its import of
`countOf` from `js/journal/journal.js` when nothing else in the file uses it. `css/views/home.css`
draws the four tiles that are left on one row at phone width (today `.home .tiles` is two columns
at 760px or less, and `repeat(auto-fit, minmax(220px, 1fr))` above), so they take the least
height; a tile keeps its label, figure and sub-line readable at 375px (the Driver may shorten a
sub-line's wording, in both languages, if it does not fit; says so in the PR). The Triage page's
journal button and its "what the board wrote since your last rescan" panel (DESIGN.md, "Triage:
folded rows and the writes count") stay: this removes a tile, not the feature.

### 4. Triage: sticky column heads, the right column in two scrollable halves, the fold keeps the place (phone)

`css/views/triage.css`, `css/components/column.css`, `js/triage/columns.js` as needed.

- On a phone, Triage fills the height left under the page header and above the bottom bar, so
  that the columns scroll inside themselves and the page does not grow with them (today
  `.triage` is `height: 100%` of a `.view` that has no fixed height, so each column is as tall as
  its cards and the user scrolls the page "a lot" to reach the last column's lower half).
- Each column's head (dot, name, count, sub-line) and each lane's head (the Backlog rows P1 to P4:
  priority chip, counts, fold chevron) stay visible while the cards under them scroll: sticky
  heads (`position: sticky` in `css/components/column.css`, the component's own sheet; the page's
  sheet places the columns only).
- The last column ("Running batch" over "Next batch") shows its two halves at once, each half
  taking half of the visible height and scrolling in itself (the existing desktop rule of
  `css/views/triage.css`, `.tri > .column[data-key="tri-last"]`, made true at phone width), so the
  "Next batch" half is in view as soon as the last column is.
- Collapsing or opening a P1 (or P2, P3, P4) box keeps the viewport where it was: the page's
  scroll, the swiped column and the column's own scroll. This is proved through the root fix of
  area 1; Triage adds no rule of its own for it.
- Desktop: unchanged, but where one rule serves both widths it serves both (for example the
  sticky heads).
- DESIGN.md: "The last column of Triage" and "Triage: folded rows and the writes count" say the
  sticky heads, the two scrolling halves and that a fold keeps the place.

### 5. History: less vertical space, and a chronological / state switch

`js/views/history.js`, `js/views/history-filter.js`, `css/views/history.css`, `js/i18n/en-history.js`
and `fr-history.js`.

- Less vertical space on a phone: the head (period name, the Day / Week / Month chips, the
  previous / next / Today buttons), the filters, the five figures and each event row take fewer
  lines. Today `.histview .hkpis` is two columns and `.hrow` a single column of three stacked
  lines at 760px or less. What the page shows is unchanged (the figures, the chips, the filters,
  the row's words); only its layout is tightened. A row keeps its one-line title with an
  ellipsis and its full title in `title` (DESIGN.md's rule).
- A switch of two buttons, "Chronological" and "By state" (both languages), sits in the head, in
  the shape of the existing period chips (`.lab.lbtn`, `aria-pressed`). Chronological is today's
  view, one block per day. By state groups the same events, after the same filters, under four
  groups, in this order: merged (the `merged` kind), to review (the `opened` kind: a PR opened),
  closed (the `dropped` kind) and Releases (the `releases` kind: a version), each with its own
  head and its count and the rows in the same order of time inside it, with the same row, so a
  row opens what it opens today. The word of each of the first three groups is the state chip's
  word the page already shows (`history.kind.*`), and "Releases" is a new i18n key in both
  languages; no new colour, component, token or chart. A group with no event is not drawn.
- The choice is kept in the device's preference, as Triage's fold is (`setPref` / `pref` of
  `js/core/store.js`, a key such as `historyView`, read when the page draws, `chronological`
  when the preference holds anything else): it survives a reload and a return to the page, is not
  an address key (`hp`, `hd` stay what they are) and is not the session's store like the filters.
- On "All projects" the switch and the filters act on the whole answer, as the filters do today.
- DESIGN.md, "History": the switch, the four groups, the device preference and the phone layout.

### 6. Words, tests, DESIGN.md

- Every new string goes through `t()`, with the same key in `en` and `fr` files (the existing
  tests of `tests/test_board_history_client.py` and the design test check the keys and the
  token rules).
- Tests (parametrized, in existing files; no new file unless none fits): a client-files test
  that reads the shipped `paint.js`, `shell.css`, `triage.css`, `column.css`, `home.js`,
  `history.js` and the i18n files at the head and checks the rules above (no `writtenTile`, four
  tiles; the root fix covers `.main` and unnamed scrollers; the shell's height unit; the sticky
  heads; the switch's two buttons, the four groups and the preference's key, and keys in both languages).
  A check of a shipped file reads
  that file, never a copy.
- DESIGN.md: every rule above lands in its section; the token table matches `tokens.css`.

## Out of scope

- The Batch view's layout and its graph (a vertical graph centred on the CRs in development):
  a separate CR, after a Griller grill with the owner. This CR only makes sure the viewport does
  not jump there (area 1).
- Any redesign of the desktop layout; the Costs, Configuration and Help pages (unless the shell fix
  of area 2 serves them too); the protected features of DESIGN.md (the Costs receipt, the time card).
- New server ops, topics or CLI commands; the board's Griller; the history topic's answer (the
  state view groups what the page already holds).
- Any change to a card, column or chip look beyond placement and the sticky head.

## Evidence that proves it

- `just check` passes (Linux, macOS, Windows), `just eval-dry-run` passes (the change is under
  the CLI's `src/`), and the pipeline's `just scenario (ubuntu-latest)` job is green at the PR's
  head; the Windows long gate is owed as AGENTS.md says for the change's place in the batch.
- The parametrized client-files tests of area 6, and `tests/test_board_design.py`, red before the
  change and green after.
- A phone-size run (375 x 812) of the board on the fictional demo of `docs/demo/`, with the
  Playwright harness `scripts/docs_screenshots.py` already uses (reused, not copied), for each
  area, before and after:
  - Notifications, PR and Dashboard: scroll to the end by touch scroll; the last item is fully
    above the bottom bar.
  - Home: the four tiles on one row.
  - Triage: sticky heads while a column scrolls; the last column's two halves visible and each
    scrollable; collapse P1 and read the page's, the swiped column's and the column's scroll
    positions before and after: equal.
  - A redraw on the Batch view (a record update) keeps the scroll positions.
  - History: the switch changes the view and shows the four groups; the choice is still there
    after a reload; the phone height of the page is lower than before.
- The PR's Deliverables hold phone-size screenshots from that run, captioned with the head's SHA
  (seven characters), showing no user name, home folder, network address or key (the demo shows
  none).

## Questions for the Chief of Staff

None open: the three questions of the first version are answered in `02-answers.md` (Home's tiles:
the written tile only; History: a fourth group "Releases"; the switch: the device's preference).
